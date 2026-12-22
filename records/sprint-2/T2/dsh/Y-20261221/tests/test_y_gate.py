#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Y 线测试门禁（S2-4号-Y-20261221，标准库 unittest）。

由 PM 从仓库根执行：
    python3 -B -m unittest discover -s records/sprint-2/T2/dsh/Y-20261221/tests -p test_y_gate.py -v

覆盖：
1. 盲判封存与模板保护（sha256、字节一致、空白模板）。
2. 独立公式/边界/类型/状态属性纯数学检查（不依赖被测系统，不计入真实系统通过数）。
3. 最终真实用例 CSV 与 requirements/真实用例-design.csv 的一致性与完整性。
4. 本地可运行检查日志（logs/runnable-checks.json、stdout/stderr/exit、check-commands.tsv、env-probe.txt）。
5. 交付产物（README、diff、会话导出、人工复核、handoffs、sessions）。

断言针对最终绿态：红灯阶段缺少最终 CSV/日志/材料时失败属预期，不得放宽断言。
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
Y_DIR = TESTS_DIR.parent
DSH_DIR = Y_DIR.parent
REPO_ROOT = DSH_DIR.parents[3]

TASK_ID = "S2-4号-Y-20261221"
BLIND_TEMPLATE_SHA = "a2d9505a928f5b2df04434b07ce37da3f9dc03ad56e2c82d1b46b664149368d3"
REAL_TEMPLATE_SHA = "1239b67ae229521fa4567e98e058187a5deec5f086af43e386622ac899a458e3"
BLIND_JUDGEMENTS = {"通过", "失败", "无效", "证据不足"}
LEAD_SESSION_ID = "session-d26300c8-c601-4ab7-9cf8-1485462ca2b2"
TESTER_SESSION_ID = "6891ae12-fca3-4f5f-8ffa-18a325ddecfa"
REQUIREMENTS_SESSION_ID = "24adc7b2-1b20-45ae-826f-5565bb09aaab"

TASK_PACKETS = REPO_ROOT / "records/sprint-2/T2/dsh/task-packets"
BLIND_TEMPLATE = TASK_PACKETS / "Y-首次判断.csv"
REAL_TEMPLATE = TASK_PACKETS / "真实用例模板.csv"
BLIND_MASTER = DSH_DIR / "Y-首次判断.csv"
BLIND_SEALED = Y_DIR / "first-output" / "Y-首次判断.csv"
DESIGN_CSV = Y_DIR / "requirements" / "真实用例-design.csv"
LOGS_DIR = Y_DIR / "logs"

DIFF_NAMES = (
    "01-首次判断-模板到封存.diff",
    "02-真实用例-设计到执行.diff",
    "03-保护文件哈希-前后.txt",
    "04-测试文件哈希-红绿对照.txt",
)
HANDOFF_NAMES = ("tester-blind.md", "requirements.md", "developer.md", "tester-execution.md")
SESSION_NAMES = ("lead.md", "requirements-role.md", "developer-role.md", "tester-role.md")

CHECK_IDS = (
    "ORACLE-PAGE-UNIT",
    "ORACLE-ID-DISTINCTION",
    "ORACLE-BOUNDS",
    "ORACLE-TYPES",
    "ORACLE-ALTERNATE",
    "ORACLE-REPEAT",
    "ORACLE-CONCURRENT",
    "CHECK-CSV",
    "CHECK-BLIND-SEAL",
    "CHECK-ENV-BLOCKED",
    "CHECK-EVIDENCE",
)

_ID_PATTERN = (
    r"(?:session-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
    r"|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})"
)
_PATH_WITH_SLASH = re.compile(r"(?:[A-Za-z0-9_.\-]+/)+[A-Za-z0-9_.\-\u4e00-\u9fff]+")
_PATH_STANDALONE = re.compile(
    r"(?<![A-Za-z0-9_./\-])[A-Za-z0-9_.\-\u4e00-\u9fff]+"
    r"\.(?:txt|json|jsonl|md|csv|sha256|tsv|diff|log|png|jpg|jpeg|html)"
    r"(?![A-Za-z0-9_./\-])"
)
_STRIP_CHARS = "`\"'“”‘’()（）[]【】{}<>《》,，;；。、:："


# ---------------------------------------------------------------------------
# 独立工具（不导入 run_y_checks.py，保持门禁独立可运行）
# ---------------------------------------------------------------------------
def _rel(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT))
    except Exception:
        return str(path)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _nonempty(path: Path) -> bool:
    try:
        return path.is_file() and bool(_read_text(path).strip())
    except Exception:
        return False


def _parse_table(raw):
    if not raw:
        return [], []
    header = raw[0]
    rows = [dict(zip(header, row)) for row in raw[1:] if any(c.strip() for c in row)]
    return header, rows


def _load_table(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return _parse_table(list(csv.reader(f)))


def _find_final_csv():
    for p in (
        Y_DIR / "真实用例.csv",
        Y_DIR / "deliverables" / "真实用例.csv",
        DSH_DIR / "真实用例.csv",
    ):
        if p.exists():
            return p
    return None


def _find_artifact(name: str):
    for p in (Y_DIR / name, Y_DIR / "deliverables" / name):
        if p.exists():
            return p
    return None


def _find_diff(name: str):
    for p in (Y_DIR / "diff" / name, Y_DIR / "deliverables" / "diff" / name):
        if p.exists():
            return p
    return None


def _evidence_tokens(cell: str):
    tokens = [m.group(0) for m in _PATH_WITH_SLASH.finditer(cell)]
    tokens += [m.group(0) for m in _PATH_STANDALONE.finditer(cell)]
    cleaned = []
    for tok in tokens:
        tok = tok.strip(_STRIP_CHARS)
        if tok:
            cleaned.append(tok)
    return cleaned


def _resolve_evidence_token(tok: str):
    for base in (REPO_ROOT, Y_DIR, DSH_DIR, Y_DIR / "logs"):
        try:
            p = base / tok
            if p.exists():
                return p
        except OSError:
            continue
    return None


def _developer_session_id():
    p = Y_DIR / "sessions" / "developer-role.md"
    if not p.exists():
        return None
    text = _read_text(p)
    m = re.search(r"DSH_SESSION_ID[^\n]*?(" + _ID_PATTERN + r")", text)
    if m:
        return m.group(1)
    ids = re.findall(_ID_PATTERN, text)
    return ids[0] if ids else None


# 独立预期助手（与 run_y_checks.py 各自实现，互不导入）
def _in_h1_bounds(value) -> bool:
    return Decimal("0.5") <= Decimal(str(value)) <= Decimal("1.5")


def _legal_multiplier(value) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return _in_h1_bounds(value)


def _runnable_path() -> Path:
    return LOGS_DIR / "runnable-checks.json"


# ---------------------------------------------------------------------------
# 1. 盲判封存与模板保护
# ---------------------------------------------------------------------------
class BlindSealGate(unittest.TestCase):
    def test_blind_pair_identical_and_wellformed(self):
        self.assertTrue(BLIND_MASTER.exists(), f"缺少 {_rel(BLIND_MASTER)}")
        self.assertTrue(BLIND_SEALED.exists(), f"缺少 {_rel(BLIND_SEALED)}")
        self.assertEqual(
            BLIND_MASTER.read_bytes(),
            BLIND_SEALED.read_bytes(),
            "dsh/Y-首次判断.csv 与 first-output/Y-首次判断.csv 必须字节一致",
        )
        for label, path in (("dsh/Y-首次判断.csv", BLIND_MASTER), ("first-output/Y-首次判断.csv", BLIND_SEALED)):
            header, rows = _load_table(path)
            self.assertEqual(header, ["id", "判断", "理由"], f"{label} 表头必须为 id,判断,理由")
            self.assertEqual(
                [r.get("id") for r in rows],
                ["Y-01", "Y-02", "Y-03", "Y-04"],
                f"{label} 必须恰含 Y-01~Y-04 四行",
            )
            for r in rows:
                self.assertIn(
                    (r.get("判断") or "").strip(),
                    BLIND_JUDGEMENTS,
                    f"{label} {r.get('id')} 判断必须∈{{通过,失败,无效,证据不足}}",
                )
                self.assertTrue(
                    (r.get("理由") or "").strip(),
                    f"{label} {r.get('id')} 理由不得为空",
                )

    def test_blind_template_blank_and_unchanged(self):
        self.assertTrue(BLIND_TEMPLATE.exists(), f"缺少模板 {_rel(BLIND_TEMPLATE)}")
        self.assertEqual(
            _sha256(BLIND_TEMPLATE),
            BLIND_TEMPLATE_SHA,
            "task-packets/Y-首次判断.csv 必须保持原 sha256（不得覆盖模板）",
        )
        header, rows = _load_table(BLIND_TEMPLATE)
        self.assertEqual(header, ["id", "判断", "理由"])
        self.assertEqual(
            [r.get("id") for r in rows],
            ["Y-01", "Y-02", "Y-03", "Y-04"],
        )
        for r in rows:
            self.assertEqual((r.get("判断") or "").strip(), "", f"{r.get('id')} 判断应保持空白")
            self.assertEqual((r.get("理由") or "").strip(), "", f"{r.get('id')} 理由应保持空白")

    def test_real_template_unchanged(self):
        self.assertTrue(REAL_TEMPLATE.exists(), f"缺少模板 {_rel(REAL_TEMPLATE)}")
        self.assertEqual(
            _sha256(REAL_TEMPLATE),
            REAL_TEMPLATE_SHA,
            "task-packets/真实用例模板.csv 必须保持原 sha256 1239b67a…458e3",
        )


# ---------------------------------------------------------------------------
# 2. 独立公式 / 边界 / 类型 / 状态属性（纯数学，不计真实系统通过数）
# ---------------------------------------------------------------------------
class OracleGate(unittest.TestCase):
    def test_oracle_page_unit(self):
        raw = Decimal("30.16272930776498") * Decimal("1.0") * Decimal("100")
        page = raw.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
        self.assertEqual(raw, Decimal("3016.272930776498"), "独立公式计算值异常")
        self.assertEqual(
            page,
            Decimal("3016.2729"),
            "30.16272930776498×1.0×100 四舍五入4位应=3016.2729（与Y-01页面一致）",
        )

    def test_oracle_id_distinction(self):
        line_page = (Decimal("30.16272930776498") * Decimal("100")).quantize(
            Decimal("0.0001"), rounding=ROUND_HALF_UP
        )
        bus_page = (Decimal("0.9991989968543008") * Decimal("100")).quantize(
            Decimal("0.0001"), rounding=ROUND_HALF_UP
        )
        self.assertEqual(bus_page, Decimal("99.9199"), "BUS-LOAD 0.9991989968543008×100 修约应为99.9199")
        self.assertNotEqual(bus_page, Decimal("3016.2729"), "BUS-LOAD 页面折算不得等于占位页面值")
        self.assertEqual(line_page, Decimal("3016.2729"), "LINE-1 原值×100 应与页面单位对应")
        self.assertNotEqual(bus_page, line_page, "节点值与线路页面值必须按ID区分")

    def test_oracle_bounds(self):
        cases = [
            ("0.5", True),
            ("1.0", True),
            ("1.5", True),
            ("0.49", False),
            ("1.51", False),
        ]
        for value, expected_legal in cases:
            self.assertEqual(
                _in_h1_bounds(value),
                expected_legal,
                f"边界假设H1=[0.5,1.5]下 {value} 应{'合法' if expected_legal else '越界'}",
            )

    def test_oracle_types(self):
        omitted = object()

        def classify(value):
            if value is omitted:
                return "default"
            if isinstance(value, bool):
                return "illegal"
            if isinstance(value, (int, float, Decimal)):
                return "legal"
            return "illegal"

        self.assertEqual(classify("1.0"), "illegal", "字符串“1.0”属非法类型，不得做数字转换")
        self.assertEqual(classify(True), "illegal", "布尔true属非法类型，不得按1处理")
        self.assertEqual(classify(None), "illegal", "null属非法类型，不得按默认倍率处理")
        self.assertEqual(classify(omitted), "default", "字段省略应取默认倍率（合法）")
        for value in (0.6, 0.75, 1.0, 1.25, 1.4):
            self.assertEqual(classify(value), "legal", f"数值内点 {value} 应为合法类型")

    def test_oracle_alternate(self):
        sequence = [1.0, 1.51, 0.75]
        deltas = [1 if _legal_multiplier(v) else 0 for v in sequence]
        self.assertEqual(deltas, [1, 0, 1], "交替1.0/1.51/0.75 的合法/非法序列应为 合法/非法/合法")
        self.assertEqual(sum(deltas), 2, "交替序列期望历史增量应独立算得 h+2")

    def test_oracle_repeat(self):
        sequence = [1.0, 1.0]
        self.assertTrue(all(_legal_multiplier(v) for v in sequence), "重复请求1.0两次均应合法")
        self.assertEqual(sum(1 for v in sequence if _legal_multiplier(v)), 2, "重复两次期望历史增量应为 h+2")

    def test_oracle_concurrent(self):
        multipliers = [0.6, 1.0, 1.4]
        self.assertEqual(len(set(multipliers)), 3, "并发倍率应互不相同")
        self.assertTrue(all(_legal_multiplier(v) for v in multipliers), "并发0.6/1.0/1.4均应合法")
        self.assertEqual(
            sum(1 for v in multipliers if _legal_multiplier(v)),
            3,
            "并发3个合法请求期望历史增量应独立算得 h+3",
        )


# ---------------------------------------------------------------------------
# 3. 最终真实用例 CSV
# ---------------------------------------------------------------------------
class FinalCsvGate(unittest.TestCase):
    def _final(self):
        p = _find_final_csv()
        self.assertIsNotNone(
            p,
            "缺少最终 真实用例.csv（候选 Y-20261221/真实用例.csv 或 deliverables/真实用例.csv）",
        )
        return p

    def _tables(self):
        self.assertTrue(REAL_TEMPLATE.exists(), f"缺少模板 {_rel(REAL_TEMPLATE)}")
        tpl_header, _ = _load_table(REAL_TEMPLATE)
        self.assertTrue(tpl_header, "真实用例模板缺少表头")
        self.assertTrue(DESIGN_CSV.exists(), f"缺少 {_rel(DESIGN_CSV)}")
        d_header, d_rows = _load_table(DESIGN_CSV)
        f_header, f_rows = _load_table(self._final())
        return tpl_header, d_header, d_rows, f_header, f_rows

    def test_header_and_rows(self):
        tpl, dh, dr, fh, fr = self._tables()
        self.assertEqual(fh, tpl, "最终真实用例.csv 表头必须与模板完全一致")
        self.assertEqual(dh, tpl, "requirements/真实用例-design.csv 表头必须与模板完全一致")
        self.assertEqual(len(dr), 16, "design 数据行数应为16")
        self.assertEqual(len(fr), 16, "最终表数据行数应为16")

    def test_ids_unique_and_one_to_one(self):
        _, _, dr, _, fr = self._tables()

        def ids(rows, key):
            return [(r.get(key) or "") for r in rows]

        d_ids, f_ids = ids(dr, "用例ID"), ids(fr, "用例ID")
        d_dups, f_dups = ids(dr, "去重ID"), ids(fr, "去重ID")
        self.assertEqual(len(d_ids), len(set(d_ids)), "design 用例ID必须唯一")
        self.assertEqual(len(f_ids), len(set(f_ids)), "最终表 用例ID必须唯一")
        self.assertEqual(len(d_dups), len(set(d_dups)), "design 去重ID必须唯一")
        self.assertEqual(len(f_dups), len(set(f_dups)), "最终表 去重ID必须唯一")
        self.assertEqual(set(d_ids), set(f_ids), "design 与最终表 用例ID集合必须一致")
        self.assertEqual(
            {r.get("用例ID"): r.get("去重ID") for r in dr},
            {r.get("用例ID"): r.get("去重ID") for r in fr},
            "design 与最终表 用例ID→去重ID 必须一一对应",
        )

    def test_expected_matches_design(self):
        _, _, dr, _, fr = self._tables()
        d_exp = {r.get("用例ID"): r.get("预期") for r in dr}
        f_exp = {r.get("用例ID"): r.get("预期") for r in fr}
        self.assertEqual(set(f_exp), set(d_exp), "最终表与design 用例ID集合不一致")
        for cid in sorted(d_exp):
            self.assertEqual(f_exp[cid], d_exp[cid], f"{cid} 最终表“预期”列与design不一致")

    def test_no_synthetic_rows(self):
        _, _, _, _, fr = self._tables()
        synthetic = {"Y-01", "Y-02", "Y-03", "Y-04"}
        for r in fr:
            cid = (r.get("用例ID") or "").strip()
            self.assertNotIn(cid, synthetic, f"最终表不得含合成行 {cid}")
            self.assertIsNone(re.match(r"^Y-0[1-4]$", cid), f"最终表不得含合成行 {cid}")

    def test_statuses(self):
        _, _, dr, _, fr = self._tables()
        for r in dr:
            self.assertEqual(
                (r.get("执行状态") or "").strip(),
                "未执行",
                f"design {r.get('用例ID')} 状态应全部为未执行",
            )
        seen = {}
        for r in fr:
            st = (r.get("执行状态") or "").strip()
            seen[st] = seen.get(st, 0) + 1
            self.assertIn(st, ("阻塞", "未执行"), f"最终表 {r.get('用例ID')} 状态“{st}”应∈{{阻塞,未执行}}")
            self.assertNotIn(st, ("通过", "失败"), f"最终表 {r.get('用例ID')} 不得记为{st}")
        self.assertEqual(sum(seen.values()), 16, "最终表16行状态齐全")
        self.assertNotIn("通过", seen, "最终表不得出现“通过”状态")
        self.assertNotIn("失败", seen, "最终表不得出现“失败”状态")

    def test_fields_nonempty_and_evidence_paths_exist(self):
        _, _, _, _, fr = self._tables()
        for r in fr:
            cid = r.get("用例ID") or "<无ID>"
            for key in ("实际", "原始证据", "缺陷ID", "复测"):
                self.assertTrue(
                    (r.get(key) or "").strip(),
                    f"最终表 {cid} 的“{key}”不得为空",
                )
            cell = r.get("原始证据") or ""
            tokens = _evidence_tokens(cell)
            self.assertTrue(tokens, f"最终表 {cid} 原始证据未包含可解析的证据路径：{cell!r}")
            for tok in tokens:
                self.assertIsNotNone(
                    _resolve_evidence_token(tok),
                    f"最终表 {cid} 原始证据引用路径不存在：{tok}",
                )


# ---------------------------------------------------------------------------
# 4. 本地可运行检查日志
# ---------------------------------------------------------------------------
class RunnableChecksGate(unittest.TestCase):
    def _runnable(self):
        p = _runnable_path()
        self.assertTrue(p.exists(), f"缺少 {_rel(p)}")
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            self.fail(f"{_rel(p)} 不是合法JSON：{exc}")

    def test_checks_all_pass_and_ids(self):
        data = self._runnable()
        self.assertIn("checks", data, "runnable-checks.json 缺少 checks")
        checks = data["checks"]
        self.assertIsInstance(checks, list, "checks 应为列表")
        self.assertTrue(checks, "checks 不得为空")
        for c in checks:
            for key in ("id", "category", "status", "expected", "actual"):
                self.assertIn(key, c, f"检查项缺少字段 {key}：{c}")
        ids = [c["id"] for c in checks]
        self.assertEqual(len(ids), len(set(ids)), "检查项ID不得重复")
        self.assertEqual(set(ids), set(CHECK_IDS), "检查项ID集合与门禁约定不一致")
        failed = [c["id"] for c in checks if c["status"] != "通过"]
        self.assertEqual(failed, [], f"存在未通过的本地检查：{failed}")
        self.assertIn("不是真实系统执行结果", data.get("note", ""), "note 须声明不是真实系统执行结果")
        self.assertIn("真实通过数=0", data.get("note", ""), "note 须声明真实通过数=0")

    def test_summary(self):
        data = self._runnable()
        self.assertIn("summary", data, "runnable-checks.json 缺少 summary")
        s = data["summary"]
        self.assertEqual(s.get("real_system_total"), 16, "真实系统总数应为16")
        self.assertEqual(s.get("real_system_pass"), 0, "真实系统通过数应为0")
        self.assertIs(s.get("synthetic_blind_not_counted"), True, "synthetic_blind_not_counted 应为 true")
        blocked = s.get("real_system_blocked")
        not_exec = s.get("real_system_not_executed")
        self.assertIsInstance(blocked, int, "summary.real_system_blocked 应为整数")
        self.assertIsInstance(not_exec, int, "summary.real_system_not_executed 应为整数")
        self.assertEqual(blocked + not_exec, 16, "阻塞+未执行应=16")
        self.assertEqual(s.get("real_system_blocked_plus_not_executed"), 16, "阻塞+未执行合计字段应=16")
        counts = s.get("status_counts", {})
        self.assertEqual(counts.get("通过", 0), 0, "status_counts.通过 应为0")
        self.assertEqual(counts.get("失败", 0), 0, "status_counts.失败 应为0")
        self.assertEqual(counts.get("阻塞", 0), blocked, "status_counts.阻塞 应与 summary 一致")
        self.assertEqual(counts.get("未执行", 0), not_exec, "status_counts.未执行 应与 summary 一致")
        # 与最终 CSV 实际状态计数核对
        final = _find_final_csv()
        self.assertIsNotNone(final, "缺少最终 真实用例.csv，无法核对 summary 状态计数")
        _, rows = _load_table(final)
        csv_counts = {}
        for r in rows:
            st = (r.get("执行状态") or "").strip()
            csv_counts[st] = csv_counts.get(st, 0) + 1
        self.assertEqual(blocked, csv_counts.get("阻塞", 0), "summary阻塞数应与最终CSV一致")
        self.assertEqual(not_exec, csv_counts.get("未执行", 0), "summary未执行数应与最终CSV一致")
        self.assertEqual(csv_counts.get("通过", 0), 0, "最终CSV不得有通过")
        self.assertEqual(csv_counts.get("失败", 0), 0, "最终CSV不得有失败")

    def test_output_logs_exist_exit_zero(self):
        names = ("runnable-checks.stdout.txt", "runnable-checks.stderr.txt", "runnable-checks.exit.txt")
        for name in names:
            self.assertTrue((LOGS_DIR / name).exists(), f"缺少 logs/{name}")
        exit_text = _read_text(LOGS_DIR / "runnable-checks.exit.txt")
        self.assertEqual(exit_text.strip(), "0", "logs/runnable-checks.exit.txt 应为 0")
        stdout = _read_text(LOGS_DIR / "runnable-checks.stdout.txt")
        self.assertTrue(stdout.strip(), "logs/runnable-checks.stdout.txt 不得为空")
        self.assertIn("不是真实系统执行结果", stdout, "stdout 须含非真实系统执行声明")

    def test_check_commands_tsv(self):
        p = LOGS_DIR / "check-commands.tsv"
        self.assertTrue(p.exists(), "缺少 logs/check-commands.tsv")
        text = _read_text(p)
        lines = [ln for ln in text.splitlines() if ln.strip()]
        self.assertGreaterEqual(len(lines), 2, "check-commands.tsv 应含表头与至少一条命令")
        self.assertIn("run_y_checks.py", text, "check-commands.tsv 应记录 run_y_checks.py 命令")
        low = text.lower()
        self.assertTrue(
            ("退出码" in text) or ("exit" in low) or ("rc" in low),
            "check-commands.tsv 应含退出码列标识",
        )
        found_zero = False
        for ln in lines:
            if "run_y_checks.py" not in ln:
                continue
            last = ln.split("\t")[-1].strip()
            if last.isdigit() and int(last) == 0:
                found_zero = True
                continue
            m = re.search(r"(\d+)\s*$", ln)
            if m and int(m.group(1)) == 0:
                found_zero = True
        self.assertTrue(found_zero, "check-commands.tsv 中 run_y_checks.py 的退出码应为0")

    def test_env_probe(self):
        p = LOGS_DIR / "env-probe.txt"
        self.assertTrue(p.exists(), "缺少 logs/env-probe.txt")
        text = _read_text(p)
        self.assertIn("provided_in_allowed_inputs=no", text, "env-probe.txt 应含 provided_in_allowed_inputs=no")
        self.assertIn("task_id=" + TASK_ID, text, "env-probe.txt 应含任务ID")
        self.assertIn("no simulation API/UI listener", text, "env-probe.txt 应记录无仿真服务入口")


# ---------------------------------------------------------------------------
# 5. 交付产物
# ---------------------------------------------------------------------------
class DeliverablesGate(unittest.TestCase):
    def test_readme_and_diffs(self):
        readme = _find_artifact("README.md")
        self.assertIsNotNone(readme, "缺少 README.md（Y-20261221/ 或 deliverables/）")
        text = _read_text(readme)
        self.assertIn(TASK_ID, text, f"{_rel(readme)} 须含任务ID {TASK_ID}")
        for name in DIFF_NAMES:
            p = _find_diff(name)
            self.assertIsNotNone(p, f"缺少 diff/{name}")
            self.assertTrue(_nonempty(p), f"diff/{name} 不得为空")

    def test_session_export(self):
        export = _find_artifact("会话导出.md")
        self.assertIsNotNone(export, "缺少 会话导出.md（Y-20261221/ 或 deliverables/）")
        text = _read_text(export)
        self.assertIn("脱敏", text, "会话导出.md 须含“脱敏”")
        for label, sid in (
            ("lead", LEAD_SESSION_ID),
            ("tester", TESTER_SESSION_ID),
            ("requirements", REQUIREMENTS_SESSION_ID),
        ):
            self.assertIn(sid, text, f"会话导出.md 须含{label} DSH_SESSION_ID")
        dev_id = _developer_session_id()
        self.assertIsNotNone(dev_id, "未能从 sessions/developer-role.md 提取developer DSH_SESSION_ID")
        self.assertIn(dev_id, text, "会话导出.md 须含developer DSH_SESSION_ID")
        self.assertNotIn("/Users/xiewanzhi", text, "会话导出.md 不得含本机绝对路径 /Users/xiewanzhi")

    def test_manual_review(self):
        p = _find_artifact("人工复核.md")
        self.assertIsNotNone(p, "缺少 人工复核.md（Y-20261221/ 或 deliverables/）")
        text = _read_text(p)
        self.assertTrue(text.strip(), "人工复核.md 不得为空")
        for kw in ("复核", "合成", "阻塞"):
            self.assertIn(kw, text, f"人工复核.md 须含“{kw}”")

    def test_handoffs(self):
        for name in HANDOFF_NAMES:
            p = Y_DIR / "handoffs" / name
            self.assertTrue(p.exists(), f"缺少 handoffs/{name}")
            self.assertTrue(_nonempty(p), f"handoffs/{name} 不得为空")

    def test_sessions(self):
        texts = {}
        for name in SESSION_NAMES:
            p = Y_DIR / "sessions" / name
            self.assertTrue(p.exists(), f"缺少 sessions/{name}")
            text = _read_text(p)
            texts[name] = text
            self.assertIn("DSH_SESSION_ID", text, f"sessions/{name} 须含“DSH_SESSION_ID”")
            self.assertIn("工具调用", text, f"sessions/{name} 须含“工具调用”")
        self.assertIn(LEAD_SESSION_ID, texts["lead.md"], "sessions/lead.md 须含 lead 会话ID")
        self.assertIn(REQUIREMENTS_SESSION_ID, texts["requirements-role.md"], "sessions/requirements-role.md 须含 requirements 会话ID")
        self.assertIn(TESTER_SESSION_ID, texts["tester-role.md"], "sessions/tester-role.md 须含 tester 会话ID")
        self.assertIsNotNone(_developer_session_id(), "sessions/developer-role.md 须写developer会话ID")


if __name__ == "__main__":
    unittest.main(verbosity=2)
