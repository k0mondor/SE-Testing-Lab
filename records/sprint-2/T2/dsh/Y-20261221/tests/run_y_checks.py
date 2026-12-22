#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Y 线本地可运行检查脚本（S2-4号-Y-20261221）。

声明：本脚本只做独立公式/边界/类型/状态属性等本地可运行检查，并核对最终 CSV
与交付产物完整性；它 **不是真实系统执行结果**。当前环境无仿真服务/API 入口、
无工程师账号、无目标服务版本锁定，真实系统 16 条用例均阻塞，真实通过数=0；
合成盲判不计入真实通过数，也不作为唯一预期来源。

用法（从仓库根执行）：
    python3 -B records/sprint-2/T2/dsh/Y-20261221/tests/run_y_checks.py

输出：
    - stdout：可读检查结果（包装命令重定向到 logs/runnable-checks.stdout.txt）
    - logs/runnable-checks.json：checks[{id,category,status,expected,actual}] 与 summary
退出码：全部本地检查通过才为 0，否则为 1。
说明：runnable-checks.stdout.txt/.stderr.txt/.exit.txt 与 check-commands.tsv 由
包装命令生成，本脚本自身不写这些文件；test_y_gate.py 在运行后统一复核。
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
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
ENV_PROBE = Y_DIR / "logs" / "env-probe.txt"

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
CATEGORIES = {
    "ORACLE-PAGE-UNIT": "独立公式/单位（本地纯数学，非真实系统执行）",
    "ORACLE-ID-DISTINCTION": "独立公式/节点线路ID区分（本地纯数学，非真实系统执行）",
    "ORACLE-BOUNDS": "独立边界H1[0.5,1.5]（本地纯数学，非真实系统执行）",
    "ORACLE-TYPES": "独立类型规则（本地纯数学，非真实系统执行）",
    "ORACLE-ALTERNATE": "状态属性-交替期望计数（本地纯数学，非真实系统执行）",
    "ORACLE-REPEAT": "状态属性-重复期望计数（本地纯数学，非真实系统执行）",
    "ORACLE-CONCURRENT": "状态属性-并发期望计数（本地纯数学，非真实系统执行）",
    "CHECK-CSV": "最终用例CSV完整性",
    "CHECK-BLIND-SEAL": "盲判封存与模板保护",
    "CHECK-ENV-BLOCKED": "环境阻塞事实",
    "CHECK-EVIDENCE": "交付产物完整性（不含本次运行自产日志）",
}

DISCLAIMER = "本地可运行检查，不是真实系统执行结果；真实系统 16 条均阻塞，真实通过数=0"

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
# 基础工具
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


def _read_csv_raw(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))


def _parse_table(raw):
    if not raw:
        return [], []
    header = raw[0]
    rows = [dict(zip(header, row)) for row in raw[1:] if any(c.strip() for c in row)]
    return header, rows


def _load_table(path: Path):
    return _parse_table(_read_csv_raw(path))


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


def _in_h1_bounds(value) -> bool:
    return Decimal("0.5") <= Decimal(str(value)) <= Decimal("1.5")


def _legal_multiplier(value) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    return _in_h1_bounds(value)


# ---------------------------------------------------------------------------
# ORACLE：独立公式 / 边界 / 类型 / 状态属性（纯数学，不依赖被测系统）
# ---------------------------------------------------------------------------
def check_oracle_page_unit():
    raw = Decimal("30.16272930776498") * Decimal("1.0") * Decimal("100")
    page = raw.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    ok = page == Decimal("3016.2729")
    expected = (
        "默认倍率1.0下 LINE-1 页面%=30.16272930776498×1.0×100=3016.272930776498，"
        "按四舍五入保留4位=3016.2729（与Y-01页面值一致）"
    )
    actual = f"未修约={raw}；修约后={page}；Y-01页面=3016.2729；一致={ok}"
    return ok, expected, actual


def check_oracle_id_distinction():
    line_page = (Decimal("30.16272930776498") * Decimal("100")).quantize(
        Decimal("0.0001"), rounding=ROUND_HALF_UP
    )
    bus_page = (Decimal("0.9991989968543008") * Decimal("100")).quantize(
        Decimal("0.0001"), rounding=ROUND_HALF_UP
    )
    placeholder = Decimal("3016.2729")
    ok = (
        line_page == placeholder
        and bus_page != placeholder
        and bus_page == Decimal("99.9199")
        and bus_page != line_page
    )
    expected = (
        "按ID区分：LINE-1 原值30.16272930776498×100→页面3016.2729（与占位页面一致）；"
        "BUS-LOAD 0.9991989968543008×100→99.9199≠3016.2729，不得用节点值代替线路页面值"
    )
    actual = f"LINE-1折算={line_page}；BUS-LOAD折算={bus_page}；占位页面={placeholder}"
    return ok, expected, actual


def check_oracle_bounds():
    cases = [
        ("0.5", True),
        ("1.0", True),
        ("1.5", True),
        ("0.49", False),
        ("1.51", False),
    ]
    bad = []
    seen = []
    for value, expected_legal in cases:
        got = _in_h1_bounds(value)
        seen.append(f"{value}->{'合法' if got else '越界'}")
        if got != expected_legal:
            bad.append(f"{value}: 期望{'合法' if expected_legal else '越界'} 实际{'合法' if got else '越界'}")
    ok = not bad
    expected = "边界假设H1=[0.5,1.5]（待锁定契约确认）：0.5/1.0/1.5合法，0.49/1.51越界"
    actual = "；".join(seen) if ok else "失败项：" + "；".join(bad)
    return ok, expected, actual


def check_oracle_types():
    omitted = object()

    def classify(value):
        if value is omitted:
            return "default"
        if isinstance(value, bool):
            return "illegal"
        if isinstance(value, (int, float, Decimal)):
            return "legal"
        return "illegal"

    cases = [
        ("1.0", "illegal"),
        (True, "illegal"),
        (None, "illegal"),
        (omitted, "default"),
        (1.0, "legal"),
        (0.6, "legal"),
        (0.75, "legal"),
        (1.25, "legal"),
        (1.4, "legal"),
    ]
    bad = []
    seen = []
    for value, expected_class in cases:
        got = classify(value)
        label = "<字段省略>" if value is omitted else repr(value)
        seen.append(f"{label}->{got}")
        if got != expected_class:
            bad.append(f"{label}: 期望{expected_class} 实际{got}")
    ok = not bad
    expected = (
        "类型规则：字符串“1.0”、布尔true、null均属非法类型（不得转换/按1/按默认）；"
        "字段省略取默认（合法，区别于显式null）；数值内点合法"
    )
    actual = "；".join(seen) if ok else "失败项：" + "；".join(bad)
    return ok, expected, actual


def check_oracle_alternate():
    sequence = [1.0, 1.51, 0.75]
    deltas = [1 if _legal_multiplier(v) else 0 for v in sequence]
    ok = sum(deltas) == 2 and deltas == [1, 0, 1]
    expected = "同一会话交替①合法1.0→②非法1.51→③合法0.75：合法2次、非法1次 → 历史h+2，仅①③两条"
    actual = f"逐次合法计数={deltas}，历史增量={sum(deltas)}（期望+2）"
    return ok, expected, actual


def check_oracle_repeat():
    sequence = [1.0, 1.0]
    deltas = [1 if _legal_multiplier(v) else 0 for v in sequence]
    ok = sum(deltas) == 2 and all(_legal_multiplier(v) for v in sequence)
    expected = (
        "同一会话连续两次提交相同合法请求（倍率1.0、同节点/线路）：两次均合法 → 历史h+2；"
        "假设非幂等去重（若契约规定幂等去重则停测调整）"
    )
    actual = f"逐次合法计数={deltas}，历史增量={sum(deltas)}（期望+2）"
    return ok, expected, actual


def check_oracle_concurrent():
    multipliers = [0.6, 1.0, 1.4]
    deltas = [1 if _legal_multiplier(v) else 0 for v in multipliers]
    ok = sum(deltas) == 3 and len(set(multipliers)) == 3
    expected = "并发3个不同合法请求（0.6/1.0/1.4，同步屏障同时发起）：3次均合法 → 历史h+3，无丢失/重复"
    actual = f"逐次合法计数={deltas}，历史增量={sum(deltas)}，倍率去重数={len(set(multipliers))}（期望+3）"
    return ok, expected, actual


# ---------------------------------------------------------------------------
# CHECK-BLIND-SEAL：盲判封存与模板保护
# ---------------------------------------------------------------------------
def check_blind_seal():
    failures = []
    notes = []
    if not BLIND_MASTER.exists():
        failures.append(f"缺少 {_rel(BLIND_MASTER)}")
    if not BLIND_SEALED.exists():
        failures.append(f"缺少 {_rel(BLIND_SEALED)}")
    if BLIND_MASTER.exists() and BLIND_SEALED.exists():
        if BLIND_MASTER.read_bytes() == BLIND_SEALED.read_bytes():
            notes.append("两份首次判断字节一致")
        else:
            failures.append("两份首次判断字节不一致")
    for label, path in (("dsh/Y-首次判断.csv", BLIND_MASTER), ("first-output/Y-首次判断.csv", BLIND_SEALED)):
        if not path.exists():
            continue
        try:
            raw = _read_csv_raw(path)
        except Exception as exc:
            failures.append(f"{label} 解析失败: {exc}")
            continue
        if not raw or raw[0] != ["id", "判断", "理由"]:
            failures.append(f"{label} 表头不是 id,判断,理由")
            continue
        rows = raw[1:]
        if len(rows) != 4:
            failures.append(f"{label} 数据行数={len(rows)}，应为4")
        ids = [r[0] if r else "" for r in rows]
        if ids != ["Y-01", "Y-02", "Y-03", "Y-04"]:
            failures.append(f"{label} ID序列={ids}，应为Y-01~Y-04")
        for r in rows:
            if len(r) < 3:
                failures.append(f"{label} 行不完整: {r}")
                continue
            if r[1] not in BLIND_JUDGEMENTS:
                failures.append(f"{label} {r[0]} 判断“{r[1]}”不在允许集合")
            if not r[2].strip():
                failures.append(f"{label} {r[0]} 理由为空")
    if not BLIND_TEMPLATE.exists():
        failures.append(f"缺少模板 {_rel(BLIND_TEMPLATE)}")
    else:
        sha = _sha256(BLIND_TEMPLATE)
        if sha != BLIND_TEMPLATE_SHA:
            failures.append(f"Y-首次判断模板sha256={sha}，应为{BLIND_TEMPLATE_SHA}")
        else:
            notes.append("Y-首次判断模板sha256未变")
        raw = _read_csv_raw(BLIND_TEMPLATE)
        if not raw or raw[0] != ["id", "判断", "理由"]:
            failures.append("Y-首次判断模板表头异常")
        else:
            rows = raw[1:]
            if [r[0] for r in rows] != ["Y-01", "Y-02", "Y-03", "Y-04"]:
                failures.append("Y-首次判断模板ID序列异常")
            if any(len(r) != 3 or r[1].strip() or r[2].strip() for r in rows):
                failures.append("Y-首次判断模板不再为空白模板")
            else:
                notes.append("Y-首次判断模板仍为空白")
    if not REAL_TEMPLATE.exists():
        failures.append(f"缺少模板 {_rel(REAL_TEMPLATE)}")
    else:
        sha = _sha256(REAL_TEMPLATE)
        if sha != REAL_TEMPLATE_SHA:
            failures.append(f"真实用例模板sha256={sha}，应为{REAL_TEMPLATE_SHA}")
        else:
            notes.append("真实用例模板sha256未变")
    ok = not failures
    expected = (
        "两份首次判断字节一致；表头id,判断,理由；Y-01~Y-04四行；判断∈{通过,失败,无效,证据不足}且理由非空；"
        "Y-首次判断模板sha256=a2d9505a…368d3且仍空白；真实用例模板sha256=1239b67a…458e3"
    )
    actual = "；".join(notes) if ok else "失败项：" + "；".join(failures)
    return ok, expected, actual


# ---------------------------------------------------------------------------
# CHECK-ENV-BLOCKED：环境阻塞事实
# ---------------------------------------------------------------------------
def check_env_blocked():
    if not ENV_PROBE.exists():
        return (
            False,
            "env-probe.txt 记录 provided_in_allowed_inputs=no，无仿真服务/工程师账号/版本锁定",
            f"缺少 {_rel(ENV_PROBE)}",
        )
    text = _read_text(ENV_PROBE)
    must = [
        "task_id=S2-4号-Y-20261221",
        "provided_in_allowed_inputs=no",
        "no simulation API/UI listener or credential/version spec identified",
        "8080 -> 000",
        "8000 -> 000",
        "3000 -> 000",
        "failed to connect to the docker API",
    ]
    missing = [m for m in must if m not in text]
    ok = not missing
    expected = (
        "env-probe.txt 含 provided_in_allowed_inputs=no，且记录无仿真服务/API、无工程师账号、无版本锁定、"
        "Docker不可用、8080/8000/3000无监听 → 真实系统16条均阻塞、真实通过数=0"
    )
    actual = (
        "环境探测事实具备：无仿真入口/账号/版本锁定，Docker不可用"
        if ok
        else "缺少事实：" + "；".join(missing)
    )
    return ok, expected, actual


# ---------------------------------------------------------------------------
# CHECK-CSV：最终真实用例 CSV 完整性
# ---------------------------------------------------------------------------
def check_csv():
    failures = []
    notes = []
    final = _find_final_csv()
    if not REAL_TEMPLATE.exists():
        return False, "模板存在且CSV校验通过", f"缺少模板 {_rel(REAL_TEMPLATE)}"
    tpl_header, _ = _load_table(REAL_TEMPLATE)
    if not tpl_header:
        return False, "模板含表头且CSV校验通过", "真实用例模板无表头"
    if not DESIGN_CSV.exists():
        failures.append(f"缺少 {_rel(DESIGN_CSV)}")
        design_header, design_rows = [], []
    else:
        design_header, design_rows = _load_table(DESIGN_CSV)
    if final is None:
        failures.append("缺少最终 真实用例.csv（候选 Y-20261221/真实用例.csv 或 deliverables/真实用例.csv）")
        final_header, final_rows = [], []
    else:
        final_header, final_rows = _load_table(final)

    if DESIGN_CSV.exists():
        if design_header != tpl_header:
            failures.append("design 表头与模板不完全一致")
        if len(design_rows) != 16:
            failures.append(f"design 数据行数={len(design_rows)}，应为16")
        if any((r.get("执行状态") or "").strip() != "未执行" for r in design_rows):
            failures.append("design 存在非“未执行”状态")
    if final is not None:
        if final_header != tpl_header:
            failures.append("最终表头与模板不完全一致")
        if len(final_rows) != 16:
            failures.append(f"最终表数据行数={len(final_rows)}，应为16")

    def _col(rows, key):
        return [(r.get(key) or "").strip() for r in rows]

    if design_rows and final_rows:
        d_ids = _col(design_rows, "用例ID")
        f_ids = _col(final_rows, "用例ID")
        d_dups = _col(design_rows, "去重ID")
        f_dups = _col(final_rows, "去重ID")
        if len(d_ids) != len(set(d_ids)):
            failures.append("design 用例ID不唯一")
        if len(f_ids) != len(set(f_ids)):
            failures.append("最终表 用例ID不唯一")
        if len(d_dups) != len(set(d_dups)):
            failures.append("design 去重ID不唯一")
        if len(f_dups) != len(set(f_dups)):
            failures.append("最终表 去重ID不唯一")
        if set(d_ids) != set(f_ids):
            failures.append("design 与最终表 用例ID集合不一致")
        d_map = {r.get("用例ID"): r.get("去重ID") for r in design_rows}
        f_map = {r.get("用例ID"): r.get("去重ID") for r in final_rows}
        if d_map != f_map:
            failures.append("design 与最终表 用例ID→去重ID 不一一对应")
        d_exp = {r.get("用例ID"): r.get("预期") for r in design_rows}
        bad_exp = [cid for cid, exp in ((r.get("用例ID"), r.get("预期")) for r in final_rows) if d_exp.get(cid) != exp]
        if bad_exp:
            failures.append("最终表预期与design不一致: " + ",".join(str(x) for x in bad_exp))
        bad_status = []
        for r in final_rows:
            st = (r.get("执行状态") or "").strip()
            if st not in ("阻塞", "未执行"):
                bad_status.append(f"{r.get('用例ID')}={st or '<空>'}")
        if bad_status:
            failures.append("最终表状态不在{阻塞,未执行}: " + ",".join(bad_status))
        bad_fields = []
        bad_paths = []
        for r in final_rows:
            cid = r.get("用例ID") or "<无ID>"
            for key in ("实际", "原始证据", "缺陷ID", "复测"):
                if not (r.get(key) or "").strip():
                    bad_fields.append(f"{cid}.{key}")
            tokens = _evidence_tokens(r.get("原始证据") or "")
            if not tokens:
                bad_paths.append(f"{cid}: 原始证据未包含可解析路径")
            for tok in tokens:
                if _resolve_evidence_token(tok) is None:
                    bad_paths.append(f"{cid}: {tok}")
        if bad_fields:
            failures.append("最终表存在空字段: " + ",".join(bad_fields))
        if bad_paths:
            failures.append("原始证据路径不存在/不可解析: " + "；".join(bad_paths))
        synthetic = [r.get("用例ID") for r in final_rows if (r.get("用例ID") or "") in ("Y-01", "Y-02", "Y-03", "Y-04")]
        if synthetic:
            failures.append("最终表含合成行: " + ",".join(synthetic))
        if not failures:
            counts = {}
            for r in final_rows:
                st = (r.get("执行状态") or "").strip()
                counts[st] = counts.get(st, 0) + 1
            notes.append(f"final={_rel(final)}，16行")
            notes.append("状态计数=" + ",".join(f"{k}:{v}" for k, v in sorted(counts.items())))
            notes.append("预期与design逐条一致，字段非空，证据路径存在")
    ok = not failures
    expected = (
        "design与最终表表头=模板；各16行；用例ID/去重ID唯一且一一对应；最终表预期=design；"
        "无Y-01~Y-04合成行；最终表状态∈{阻塞,未执行}且无通过/失败；实际/原始证据/缺陷ID/复测非空且证据路径存在；"
        "design状态全为未执行"
    )
    actual = "；".join(notes) if ok else "失败项：" + "；".join(failures)
    return ok, expected, actual


# ---------------------------------------------------------------------------
# CHECK-EVIDENCE：交付产物完整性（自产日志由门禁在运行后复核）
# ---------------------------------------------------------------------------
def check_evidence():
    failures = []
    notes = []
    readme = _find_artifact("README.md")
    if readme is None:
        failures.append("缺少 README.md（Y-20261221/ 或 deliverables/）")
    else:
        text = _read_text(readme)
        if TASK_ID not in text:
            failures.append(f"{_rel(readme)} 未含任务ID {TASK_ID}")
        else:
            notes.append("README含任务ID")
    bad_diffs = []
    for name in DIFF_NAMES:
        p = _find_diff(name)
        if p is None:
            bad_diffs.append(f"缺少 diff/{name}")
        elif not _nonempty(p):
            bad_diffs.append(f"diff/{name} 为空")
    failures.extend(bad_diffs)
    if not bad_diffs:
        notes.append("diff/01~04存在非空")

    dev_id = _developer_session_id()
    export = _find_artifact("会话导出.md")
    if export is None:
        failures.append("缺少 会话导出.md")
    else:
        text = _read_text(export)
        if "脱敏" not in text:
            failures.append("会话导出.md 未含“脱敏”")
        for label, sid in (
            ("lead", LEAD_SESSION_ID),
            ("tester", TESTER_SESSION_ID),
            ("requirements", REQUIREMENTS_SESSION_ID),
        ):
            if sid not in text:
                failures.append(f"会话导出.md 未含{label}会话ID")
        if dev_id is None:
            failures.append("sessions/developer-role.md 未提取到developer会话ID")
        elif dev_id not in text:
            failures.append("会话导出.md 未含developer会话ID")
        if "/Users/xiewanzhi" in text:
            failures.append("会话导出.md 含 /Users/xiewanzhi")
        if not any(f.startswith("会话导出.md") for f in failures):
            notes.append("会话导出含脱敏与四角色会话ID、无本机路径")

    review = _find_artifact("人工复核.md")
    if review is None:
        failures.append("缺少 人工复核.md")
    else:
        text = _read_text(review)
        if not text.strip():
            failures.append("人工复核.md 为空")
        for kw in ("复核", "合成", "阻塞"):
            if kw not in text:
                failures.append(f"人工复核.md 未含“{kw}”")
        if not any(f.startswith("人工复核.md") for f in failures):
            notes.append("人工复核含复核/合成/阻塞")

    for name in HANDOFF_NAMES:
        p = Y_DIR / "handoffs" / name
        if not p.exists():
            failures.append(f"缺少 handoffs/{name}")
        elif not _nonempty(p):
            failures.append(f"handoffs/{name} 为空")
    for name in SESSION_NAMES:
        p = Y_DIR / "sessions" / name
        if not p.exists():
            failures.append(f"缺少 sessions/{name}")
            continue
        text = _read_text(p)
        if "DSH_SESSION_ID" not in text:
            failures.append(f"sessions/{name} 未含 DSH_SESSION_ID")
        if "工具调用" not in text:
            failures.append(f"sessions/{name} 未含 工具调用")
    for fname, sid, label in (
        ("lead.md", LEAD_SESSION_ID, "lead"),
        ("requirements-role.md", REQUIREMENTS_SESSION_ID, "requirements"),
        ("tester-role.md", TESTER_SESSION_ID, "tester"),
    ):
        p = Y_DIR / "sessions" / fname
        if p.exists() and sid not in _read_text(p):
            failures.append(f"sessions/{fname} 未含{label}会话ID")
    if dev_id is None and (Y_DIR / "sessions" / "developer-role.md").exists():
        failures.append("sessions/developer-role.md 未写developer会话ID")
    if not any(f.startswith(("handoffs/", "sessions/")) for f in failures):
        notes.append("handoffs四件与sessions四件齐全")

    ok = not failures
    expected = (
        "README含任务ID；diff/01~04存在非空；会话导出.md含“脱敏”与四角色DSH_SESSION_ID且不含/Users/xiewanzhi；"
        "人工复核.md非空且含复核/合成/阻塞；handoffs下tester-blind/requirements/developer/tester-execution非空；"
        "sessions下lead/requirements-role/developer-role/tester-role含DSH_SESSION_ID与工具调用"
    )
    actual = "；".join(notes) if ok else "失败项：" + "；".join(failures)
    return ok, expected, actual


# ---------------------------------------------------------------------------
# 汇总与输出
# ---------------------------------------------------------------------------
CHECK_FUNCS = {
    "ORACLE-PAGE-UNIT": check_oracle_page_unit,
    "ORACLE-ID-DISTINCTION": check_oracle_id_distinction,
    "ORACLE-BOUNDS": check_oracle_bounds,
    "ORACLE-TYPES": check_oracle_types,
    "ORACLE-ALTERNATE": check_oracle_alternate,
    "ORACLE-REPEAT": check_oracle_repeat,
    "ORACLE-CONCURRENT": check_oracle_concurrent,
    "CHECK-CSV": check_csv,
    "CHECK-BLIND-SEAL": check_blind_seal,
    "CHECK-ENV-BLOCKED": check_env_blocked,
    "CHECK-EVIDENCE": check_evidence,
}


def run_all_checks():
    checks = []
    for cid in CHECK_IDS:
        try:
            ok, expected, actual = CHECK_FUNCS[cid]()
        except Exception as exc:  # 本地检查自身异常也记失败，不影响真实系统结论
            ok = False
            expected = "检查项正常执行并得出通过/失败"
            actual = f"检查执行异常：{type(exc).__name__}: {exc}"
        checks.append(
            {
                "id": cid,
                "category": CATEGORIES[cid],
                "status": "通过" if ok else "失败",
                "expected": expected,
                "actual": actual,
            }
        )
    return checks


def build_summary(checks):
    counts = {"通过": 0, "失败": 0, "阻塞": 0, "未执行": 0}
    source = "unavailable"
    final = _find_final_csv()
    if final is not None:
        try:
            header, rows = _load_table(final)
            if "执行状态" in header:
                source = _rel(final)
                for row in rows:
                    st = (row.get("执行状态") or "").strip()
                    if st in counts:
                        counts[st] += 1
        except Exception:
            source = "unavailable"
    blocked = counts["阻塞"]
    not_executed = counts["未执行"]
    return {
        "real_system_total": 16,
        "real_system_pass": counts["通过"],
        "real_system_fail": counts["失败"],
        "real_system_blocked": blocked,
        "real_system_not_executed": not_executed,
        "real_system_blocked_plus_not_executed": blocked + not_executed,
        "real_system_status_counts": {k: v for k, v in counts.items() if v},
        "status_counts": counts,
        "synthetic_blind_not_counted": True,
        "real_system_status_source": source,
        "checks_total": len(checks),
        "checks_pass": sum(1 for c in checks if c["status"] == "通过"),
        "checks_fail": sum(1 for c in checks if c["status"] == "失败"),
    }


def main():
    checks = run_all_checks()
    summary = build_summary(checks)
    final = _find_final_csv()
    report = {
        "schema": "y-runnable-checks-v1",
        "task_id": TASK_ID,
        "generated_at": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"),
        "note": DISCLAIMER,
        "final_csv": _rel(final) if final is not None else None,
        "checks": checks,
        "summary": summary,
    }
    logs_dir = Y_DIR / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    out = logs_dir / "runnable-checks.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("=== Y 线本地可运行检查（S2-4号-Y-20261221）===")
    print("声明：" + DISCLAIMER + "；合成盲判不计入真实通过数。")
    for c in checks:
        print(f"[{c['status']}] {c['id']} | {c['category']}")
        print(f"    期望: {c['expected']}")
        print(f"    实际: {c['actual']}")
    print("--- 汇总 ---")
    print(f"本地检查：{summary['checks_pass']} 通过 / {summary['checks_fail']} 失败 / 共 {summary['checks_total']} 项")
    print(
        "真实系统：总数 {total}，通过 {pass_}，失败 {fail}，阻塞 {blocked}，未执行 {not_exec}；"
        "真实通过数=0，合成盲判不计入。".format(
            total=summary["real_system_total"],
            pass_=summary["real_system_pass"],
            fail=summary["real_system_fail"],
            blocked=summary["real_system_blocked"],
            not_exec=summary["real_system_not_executed"],
        )
    )
    print(f"最终CSV：{report['final_csv'] or '未找到'}")
    print(f"结果文件：{_rel(out)}")
    all_pass = summary["checks_fail"] == 0
    print("结论：全部本地检查通过（不代表真实系统用例通过）" if all_pass else "结论：存在失败本地检查（真实系统通过数仍为0）")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
