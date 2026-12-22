#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Y 线证据构建脚本（S2-4号-Y-20261221）。

从仓库根运行（仅标准库、可重复运行、覆盖生成）：
    python3 -B records/sprint-2/T2/dsh/Y-20261221/tools/build_materials.py

生成：
    README.md                              证据索引
    diff/01-首次判断-模板到封存.diff       空白模板 → 封存盲判
    diff/02-真实用例-设计到执行.diff       设计 CSV → 最终真实用例 CSV（缺失时写待重建说明）
    diff/03-保护文件哈希-前后.txt          保护文件 before/after 哈希对照
    diff/04-测试文件哈希-红绿对照.txt      state.json 冻结测试哈希 vs 当前哈希
    会话导出.md                            脱敏会话聚合（sessions/*.md + handoffs/*.md）

只读显式路径（不扫描全仓）；不读取 .env、agent-team/.runtime、密钥、meterials。
最终 真实用例.csv、sessions/lead.md、人工复核.md 尚未生成时容错，并在输出中提示待重建；
tester 写出最终 CSV、PM 补齐 lead.md 后重跑本脚本即可覆盖最终产物。退出码 0 表示构建完成。
"""
from __future__ import annotations

import csv
import difflib
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
Y_DIR = TOOLS_DIR.parent
DSH_DIR = Y_DIR.parent
REPO_ROOT = DSH_DIR.parents[3]

TASK_ID = "S2-4号-Y-20261221"
REPO_SHA = "2da00ec5e85db2cc912efe17260424304b344fdb"
LEAD_SESSION_ID = "session-d26300c8-c601-4ab7-9cf8-1485462ca2b2"
TESTER_SESSION_ID = "6891ae12-fca3-4f5f-8ffa-18a325ddecfa"
REQUIREMENTS_SESSION_ID = "24adc7b2-1b20-45ae-826f-5565bb09aaab"
TZ = timezone(timedelta(hours=8))
NOW_TEXT = datetime.now(TZ).strftime("%Y-%m-%d %H:%M:%S +08:00")

BLIND_TEMPLATE = DSH_DIR / "task-packets" / "Y-首次判断.csv"
BLIND_SEALED = DSH_DIR / "Y-首次判断.csv"
REAL_TEMPLATE = DSH_DIR / "task-packets" / "真实用例模板.csv"
DESIGN_CSV = Y_DIR / "requirements" / "真实用例-design.csv"
ENV_PROBE = Y_DIR / "logs" / "env-probe.txt"
PROTECTED_BEFORE = Y_DIR / "logs" / "protected-before.sha256"
STATE_JSON = Y_DIR / "state.json"
RED_STDERR = Y_DIR / "01-red.stderr.txt"
GREEN_STDERR = Y_DIR / "02-green.stderr.txt"
EVENTS_JSONL = Y_DIR / "events.jsonl"
GREEN_STAGES = ("green", "human-review", "ready-for-human", "finalized")
DIFF_DIR = Y_DIR / "diff"
SESSIONS_DIR = Y_DIR / "sessions"
HANDOFFS_DIR = Y_DIR / "handoffs"
DEV_SESSION = SESSIONS_DIR / "developer-role.md"
LEAD_SESSION = SESSIONS_DIR / "lead.md"

PROTECTED_TARGETS = (
    "records/sprint-2/T2/dsh/task-packets/Y.md",
    "records/sprint-2/T2/dsh/task-packets/Y-首次判断.csv",
    "records/sprint-2/T2/dsh/task-packets/真实用例模板.csv",
    "docs/team-plan/05-functional-testing.md",
    "agent-team/evidence_runner.py",
)
TEST_FILES = ("run_y_checks.py", "test_y_gate.py")
DIFF_NAMES = (
    "01-首次判断-模板到封存.diff",
    "02-真实用例-设计到执行.diff",
    "03-保护文件哈希-前后.txt",
    "04-测试文件哈希-红绿对照.txt",
)

_ID_RE = re.compile(
    r"(?:session-)?[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
)

SECRET_PATTERNS = (
    (re.compile(r"\bsk-[A-Za-z0-9_\-]{8,}"), "<REDACTED-SECRET>"),
    (re.compile(r"(?i)(Bearer\s+)[A-Za-z0-9._\-]{8,}"), r"\1<REDACTED>"),
    (
        re.compile(
            r"(?i)\b((?:API_KEY|APIKEY|API_SECRET|PASSWORD|PASSWD|SECRET|TOKEN|"
            r"ACCESS_KEY|SECRET_KEY|AUTH_TOKEN)\s*[=:]\s*)([^\s`'\"]+)"
        ),
        r"\1<REDACTED>",
    ),
)

PENDING_FINAL_CSV = (
    "最终真实用例.csv 尚未生成，待 tester 执行后重建。\n"
    "（本段为待重建占位说明，不是差异内容；tester 写出最终 CSV 后重跑本脚本将覆盖本文件为真实统一 diff。）\n"
)


# ---------------------------------------------------------------------------
# 基础工具
# ---------------------------------------------------------------------------
def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return ""


def sha256_file(path: Path):
    try:
        h = hashlib.sha256()
        with path.open("rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b""):
                h.update(chunk)
        return h.hexdigest()
    except OSError:
        return None


def rel(path: Path) -> str:
    try:
        return path.relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text if text.endswith("\n") else text + "\n", encoding="utf-8")


def find_final_csv():
    for p in (
        Y_DIR / "真实用例.csv",
        Y_DIR / "deliverables" / "真实用例.csv",
        DSH_DIR / "真实用例.csv",
    ):
        if p.exists():
            return p
    return None


def find_artifact(name: str):
    for p in (Y_DIR / name, Y_DIR / "deliverables" / name):
        if p.exists():
            return p
    return None


def developer_session_id():
    if not DEV_SESSION.exists():
        return None
    text = read_text(DEV_SESSION)
    m = re.search(r"DSH_SESSION_ID[^\n]*?(" + _ID_RE.pattern + r")", text)
    if m:
        return m.group(1)
    m = _ID_RE.search(text)
    return m.group(0) if m else None


def unified_diff_text(left_lines, right_lines, fromfile: str, tofile: str) -> str:
    return "\n".join(
        difflib.unified_diff(
            left_lines, right_lines, fromfile=fromfile, tofile=tofile, lineterm=""
        )
    )


def parse_state():
    if not STATE_JSON.exists():
        return {}, "state.json 不存在"
    try:
        return json.loads(read_text(STATE_JSON)), ""
    except (ValueError, TypeError) as exc:
        return {}, "state.json 解析失败：%s" % exc


# ---------------------------------------------------------------------------
# README.md
# ---------------------------------------------------------------------------
def env_summary_lines() -> list:
    probe = read_text(ENV_PROBE) if ENV_PROBE.exists() else ""
    if not probe:
        return ["- `logs/env-probe.txt` 不存在，环境摘要待 PM 补探。"]
    no_service = "no simulation API/UI listener" in probe
    no_account_version = "provided_in_allowed_inputs=no" in probe
    docker_bad = "failed to connect to the docker API" in probe
    fields = {}
    for line in probe.splitlines():
        if "=" in line and not line.startswith("-"):
            k, v = line.split("=", 1)
            if k in ("os", "python", "repo_sha", "task_id"):
                fields[k] = v.strip()
    lines = [
        "- 仿真服务/API 入口：%s（probe：%s）"
        % (
            "无" if no_service else "见 probe",
            "no simulation API/UI listener；3082 为 DSH Web GUI、5000 为 macOS ControlCenter"
            if no_service
            else "以 logs/env-probe.txt 为准",
        ),
        "- 工程师账号：%s（probe：provided_in_allowed_inputs=no）"
        % ("无" if no_account_version else "见 probe"),
        "- 目标服务版本：%s（probe：provided_in_allowed_inputs=no）"
        % ("无/未锁定" if no_account_version else "见 probe"),
        "- Docker：%s（probe：%s）"
        % (
            "不可用" if docker_bad else "见 probe",
            "failed to connect to the docker API" if docker_bad else "以 logs/env-probe.txt 为准",
        ),
    ]
    meta = []
    for key, label in (("os", "OS"), ("python", "Python"), ("repo_sha", "probe 仓库 SHA")):
        if fields.get(key):
            meta.append("%s=%s" % (label, fields[key]))
    if meta:
        lines.append("- 环境记录：" + "；".join(meta))
    lines.append(
        "- 结论：当前环境不具备真实系统执行条件，16 条真实用例按阻塞处理，真实通过数=0；详见 `logs/env-probe.txt`。"
    )
    return lines


def real_status_counts():
    """读取最终 真实用例.csv 的执行状态计数；无最终 CSV 时返回 (None, None)。"""
    final = find_final_csv()
    if final is None:
        return None, None
    counts = {}
    with final.open("r", encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            key = (row.get("执行状态") or "未填").strip() or "未填"
            counts[key] = counts.get(key, 0) + 1
    return counts, final


def green_exit_code(green_text: str):
    """绿态退出码：优先 02-green.exit.txt，其次 events.jsonl 的 green test 事件，最后按 OK/FAILED 推断。"""
    p = Y_DIR / "02-green.exit.txt"
    if p.exists():
        try:
            return int(read_text(p).strip())
        except ValueError:
            pass
    if EVENTS_JSONL.exists():
        for raw in reversed(read_text(EVENTS_JSONL).splitlines()):
            try:
                ev = json.loads(raw)
            except (ValueError, TypeError):
                continue
            if ev.get("kind") == "test" and ev.get("phase") == "green" and "exit_code" in ev:
                return ev.get("exit_code")
    if re.search(r"^OK", green_text, re.M) and "FAILED" not in green_text and "ERROR:" not in green_text:
        return 0
    return None


def runner_summary_lines(state: dict, state_err: str) -> list:
    if state_err:
        return ["- " + state_err + "；runner 阶段待 PM 更新。"]
    stage = state.get("stage", "未知")
    runs = state.get("runs", "?")
    retries = state.get("retries", "?")
    command = " ".join(str(x) for x in state.get("command", [])) or "未记录"
    lines = [
        "- 当前阶段：**%s**（state.json；runs=%s，retries=%s）" % (stage, runs, retries),
        "- 门禁命令：`%s`" % command,
    ]
    red_text = read_text(RED_STDERR) if RED_STDERR.exists() else ""
    if red_text:
        m = re.search(r"Ran (\d+) tests?", red_text)
        ran = m.group(1) if m else "?"
        m_fail = re.search(r"FAILED \(([^)]*)\)", red_text)
        m_ok = re.search(r"^OK", red_text, re.M)
        has_error = ("ERROR:" in red_text) or ("errors=" in (m_fail.group(1) if m_fail else ""))
        if m_fail:
            red_desc = "Ran %s tests，FAILED（%s）" % (ran, m_fail.group(1))
        elif m_ok:
            red_desc = "Ran %s tests，OK" % ran
        else:
            red_desc = "Ran %s tests，结果见 01-red.stderr.txt" % ran
        lines.append(
            "- 红态（red）首轮：%s；%s。" % (red_desc, "无 ERROR" if not has_error else "含 ERROR，需复核")
        )
        if stage == "red":
            lines.append(
                "- 红态失败原因：最终 `真实用例.csv`、`logs/runnable-checks.*` 与交付材料尚未生成（属预期红灯，非测试脚本错误）；期望绿态为 PM 运行 `tests/run_y_checks.py` 与门禁后全部通过。"
            )
    else:
        lines.append("- 红态日志 `01-red.stderr.txt` 不存在。")
    green_text = read_text(GREEN_STDERR) if GREEN_STDERR.exists() else ""
    if stage in GREEN_STAGES:
        if green_text:
            m = re.search(r"Ran (\d+) tests?", green_text)
            ran = m.group(1) if m else "?"
            m_fail = re.search(r"FAILED \(([^)]*)\)", green_text)
            ok = bool(re.search(r"^OK", green_text, re.M))
            has_error = ("ERROR:" in green_text) or ("errors=" in (m_fail.group(1) if m_fail else ""))
            exit_code = green_exit_code(green_text)
            exit_text = str(exit_code) if exit_code is not None else "未记录"
            if ok and not has_error:
                lines.append(
                    "- 绿态已通过：run %s，exit=%s，Ran %s tests OK（无 ERROR），stage=%s，runs=%s，retries=%s。"
                    % (runs, exit_text, ran, stage, runs, retries)
                )
                counts, _final = real_status_counts()
                if counts is not None:
                    real_desc = "真实系统 %d 条仍阻塞、真实通过数=%d" % (
                        counts.get("阻塞", 0),
                        counts.get("通过", 0),
                    )
                else:
                    real_desc = "真实系统 16 条仍阻塞（最终 CSV 待生成）、真实通过数=0"
                lines.append(
                    "- 口径说明：%s（门禁通过仅代表交付物/证据完整性，不代表真实系统用例通过）；合成盲判 Y-01~Y-04 不计入真实通过数。"
                    % real_desc
                )
                if stage == "human-review":
                    lines.append(
                        "- 人工复核：runner 处于 human-review（人工复核中）；待人工确认后进入 ready-for-human/finalized，最终人工验收以 `人工复核.md` 与用户确认为准。"
                    )
                elif stage == "ready-for-human":
                    lines.append(
                        "- 人工复核：runner 已进入 ready-for-human（等待人工验收）；最终人工验收待确认。"
                    )
                elif stage == "finalized":
                    lines.append(
                        "- 人工复核：runner 已进入 finalized（终态）；最终人工验收以 `人工复核.md` 与用户确认为准。"
                    )
                else:
                    lines.append(
                        "- 后续：待 PM 完成人工复核并更新 state.json（ready-for-human/finalized）；最终人工验收待确认。"
                    )
            else:
                lines.append(
                    "- 绿态（green）门禁：Ran %s tests，%s；stage=%s（runs=%s，retries=%s），需复核。"
                    % (ran, m_fail.group(1) if m_fail else "结果异常", stage, runs, retries)
                )
        else:
            lines.append(
                "- 当前阶段 stage=%s（runs=%s，retries=%s），但 `02-green.stderr.txt` 不存在，绿态结果证据待补。"
                % (stage, runs, retries)
            )
    elif stage == "red":
        lines.append(
            "- 绿态（green）：待 PM 运行 `tests/run_y_checks.py`（生成 `logs/runnable-checks.json` 等）后重跑门禁并更新 state.json。"
        )
    else:
        lines.append(
            "- 绿态（green）：state.json 当前 stage=%s，尚未记录绿态通过；待 PM 运行 `tests/run_y_checks.py` 与门禁后更新。"
            % stage
        )
    return lines


def real_csv_stats_lines() -> tuple:
    final = find_final_csv()
    design_rows = 0
    if DESIGN_CSV.exists():
        with DESIGN_CSV.open("r", encoding="utf-8-sig", newline="") as fh:
            design_rows = sum(1 for _ in csv.DictReader(fh))
    if final is None:
        lines = [
            "- 最终 `真实用例.csv`：**尚未生成，待 tester 执行后重建**（候选位置：`Y-20261221/真实用例.csv`、`deliverables/真实用例.csv`）。",
            "- 当前无真实系统执行结果：真实通过数=0；设计共 %s 条真实用例（Y-R-01~Y-R-16），均因无仿真服务/API 入口、无工程师账号、无目标服务版本、Docker 不可用而阻塞/未执行。" % design_rows,
            "- 合成盲判 Y-01~Y-04（通过 3 / 失败 1）为合成观察，**不计入真实系统通过数**。",
        ]
        return lines, False, None
    counts, _final = real_status_counts()
    counts = counts or {}
    total = sum(counts.values())
    order = ["通过", "失败", "阻塞", "无效", "证据不足", "未执行"]
    parts = []
    for key in order:
        if key in counts:
            parts.append("%s %d" % (key, counts[key]))
    for key in sorted(counts):
        if key not in order:
            parts.append("%s %d" % (key, counts[key]))
    passed = counts.get("通过", 0)
    lines = [
        "- 最终 `真实用例.csv`：`%s`（共 %d 条）" % (rel(final), total),
        "- 执行状态统计：%s" % ("；".join(parts) if parts else "无数据"),
        "- 真实系统通过数：**%d**（合成盲判不计入）。" % passed,
    ]
    return lines, True, final


def artifact_status(paths) -> str:
    exist = sum(1 for p in paths if p.exists())
    if exist == len(paths):
        return "已存在"
    if exist == 0:
        return "待生成"
    return "部分缺失"


def artifact_status_any(paths) -> str:
    """同一产物的多个候选位置：任一实际存在即“已存在”，均不存在则“待生成”。"""
    return "已存在" if any(p.exists() for p in paths) else "待生成"


def build_readme(dev_id) -> str:
    state, state_err = parse_state()
    final = find_final_csv()
    lead_status = "已存在" if LEAD_SESSION.exists() else "待 PM 写入"
    review = find_artifact("人工复核.md")
    lines = []
    add = lines.append
    add("# Y-20261221 证据索引（%s）" % TASK_ID)
    add("")
    add("> 任务ID：**%s**（任务包标题 S2-537762a-Y，Y 线独立 DSH）；仓库 SHA：`%s`。" % (TASK_ID, REPO_SHA))
    add("> 生成方式：`python3 -B records/sprint-2/T2/dsh/Y-20261221/tools/build_materials.py`（仅标准库，可重复运行，覆盖生成；生成时间 %s）。" % NOW_TEXT)
    add("")
    add("## 1. 角色与 DSH 会话")
    add("")
    add("| 角色 | 预设 | DSH 会话ID | 记录 |")
    add("| --- | --- | --- | --- |")
    add("| lead（PM） | 统筹 | `%s` | `sessions/lead.md`（%s） |" % (LEAD_SESSION_ID, lead_status))
    add("| tester | test-engineer | `%s` | `sessions/tester-role.md`（%s） |" % (TESTER_SESSION_ID, "已存在" if (SESSIONS_DIR / "tester-role.md").exists() else "待写入"))
    add("| requirements | requirements-analyst | `%s` | `sessions/requirements-role.md`（%s） |" % (REQUIREMENTS_SESSION_ID, "已存在" if (SESSIONS_DIR / "requirements-role.md").exists() else "待写入"))
    add("| developer | developer | %s | `sessions/developer-role.md`（从该文件读取） |" % (("`%s`" % dev_id) if dev_id else "待写入 sessions/developer-role.md"))
    add("")
    add("## 2. 环境摘要")
    add("")
    lines.extend(env_summary_lines())
    add("")
    add("## 3. Runner 阶段与红绿结果")
    add("")
    lines.extend(runner_summary_lines(state, state_err))
    add("")
    add("## 4. 真实用例状态统计")
    add("")
    stats_lines, has_final, _ = real_csv_stats_lines()
    lines.extend(stats_lines)
    add("")
    add("## 5. 产物索引与用途")
    add("")
    add("| 产物 | 用途 | 状态 |")
    add("| --- | --- | --- |")
    rows = [
        ("records/sprint-2/T2/dsh/task-packets/Y.md", "任务包（只读）", [DSH_DIR / "task-packets" / "Y.md"]),
        ("records/sprint-2/T2/dsh/task-packets/真实用例模板.csv", "最终 CSV 表头模板（只读、未修改）", [REAL_TEMPLATE]),
        ("records/sprint-2/T2/dsh/task-packets/Y-首次判断.csv", "盲判空白模板（只读、未修改）", [BLIND_TEMPLATE]),
        ("records/sprint-2/T2/dsh/Y-首次判断.csv", "封存盲判（Y-01~Y-04）", [BLIND_SEALED]),
        ("first-output/", "盲判封存副本、seal.sha256、封存说明", [Y_DIR / "first-output" / "Y-首次判断.csv", Y_DIR / "first-output" / "seal.sha256", Y_DIR / "first-output" / "README.md"]),
        ("requirements/真实用例-design.csv", "16 条真实用例设计（Y-R-01~Y-R-16）", [DESIGN_CSV]),
        ("requirements/用例设计说明.md", "独立预期、公式、边界假设与锁定约定", [Y_DIR / "requirements" / "用例设计说明.md"]),
        ("真实用例.csv", "最终执行结果（执行状态、原始证据、缺陷ID、复测）", [final] if final else [Y_DIR / "真实用例.csv"]),
        ("diff/01-首次判断-模板到封存.diff", "空白模板 → 封存盲判统一 diff", [DIFF_DIR / DIFF_NAMES[0]]),
        ("diff/02-真实用例-设计到执行.diff", "设计 → 最终执行 CSV 统一 diff（未生成时写明待重建）", [DIFF_DIR / DIFF_NAMES[1]]),
        ("diff/03-保护文件哈希-前后.txt", "保护文件 before/after 哈希对照", [DIFF_DIR / DIFF_NAMES[2]]),
        ("diff/04-测试文件哈希-红绿对照.txt", "state.json 冻结测试哈希 vs 当前哈希", [DIFF_DIR / DIFF_NAMES[3]]),
        ("会话导出.md", "四角色会话与交接的脱敏聚合", [Y_DIR / "会话导出.md"]),
        ("人工复核.md", "最终人工验收（复核/合成/阻塞）", artifact_status_any([Y_DIR / "人工复核.md", Y_DIR / "deliverables" / "人工复核.md"])),
        ("logs/env-probe.txt", "环境探测原始输出", [ENV_PROBE]),
        ("logs/protected-before.sha256", "保护文件基线哈希", [PROTECTED_BEFORE]),
        ("logs/runnable-checks.json/.stdout.txt/.stderr.txt/.exit.txt、logs/check-commands.tsv", "本地可运行检查与命令记录（PM 运行后生成）", [Y_DIR / "logs" / "runnable-checks.json", Y_DIR / "logs" / "runnable-checks.stdout.txt", Y_DIR / "logs" / "runnable-checks.stderr.txt", Y_DIR / "logs" / "runnable-checks.exit.txt", Y_DIR / "logs" / "check-commands.tsv"]),
        ("01-red.stderr.txt", "red 首轮门禁原始输出", [RED_STDERR]),
        ("state.json、events.jsonl", "runner 状态与事件记录", [STATE_JSON, Y_DIR / "events.jsonl"]),
        ("tests/run_y_checks.py、tests/test_y_gate.py", "冻结的本地可运行检查与门禁脚本", [Y_DIR / "tests" / "run_y_checks.py", Y_DIR / "tests" / "test_y_gate.py"]),
        ("sessions/lead.md、requirements-role.md、developer-role.md、tester-role.md", "四角色会话记录", [SESSIONS_DIR / "lead.md", SESSIONS_DIR / "requirements-role.md", SESSIONS_DIR / "developer-role.md", SESSIONS_DIR / "tester-role.md"]),
        ("handoffs/tester-blind.md、requirements.md、developer.md、tester-execution.md", "各角色交接", [HANDOFFS_DIR / "tester-blind.md", HANDOFFS_DIR / "requirements.md", HANDOFFS_DIR / "developer.md", HANDOFFS_DIR / "tester-execution.md"]),
        ("tools/build_materials.py", "本证据构建脚本", [Y_DIR / "tools" / "build_materials.py"]),
    ]
    for name, purpose, paths in rows:
        status = paths if isinstance(paths, str) else artifact_status(paths)
        add("| `%s` | %s | %s |" % (name, purpose, status))
    add("")
    add("## 6. 验收口径与待确认项")
    add("")
    add("- 合成盲判（Y-01~Y-04）仅用于首次判断封存，**不计入真实系统通过数**；真实系统 16 条用例均阻塞，真实通过数=0（无仿真服务/API 入口、无工程师账号、无目标服务版本、Docker 不可用）。")
    if has_final:
        add("- 真实用例状态以最终 `真实用例.csv` 为准（见 §4）。")
    else:
        add("- 最终 `真实用例.csv` 尚未生成，待 tester 执行后重建；本索引与本目录 diff 由 PM 重跑 `tools/build_materials.py` 覆盖更新。")
    add("- 最终人工验收：**待确认**（`人工复核.md` %s；由 PM/人工复核确认后更新）。" % ("已生成，待人工确认" if review else "尚未生成，待 PM/人工写入"))
    add("- 脱敏会话聚合见 `会话导出.md`；本索引与 diff 只读显式路径生成，不含密钥、`.env`、`agent-team/.runtime`、`meterials` 内容。")
    add("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# diff/01~04
# ---------------------------------------------------------------------------
def build_diff_01() -> str:
    lines = [
        "# 01 首次判断：空白模板 → 封存盲判（%s）" % TASK_ID,
        "# 左：records/sprint-2/T2/dsh/task-packets/Y-首次判断.csv（只读空白模板，未修改）",
        "# 右：records/sprint-2/T2/dsh/Y-首次判断.csv（封存盲判，Y-01~Y-04）",
        "# 生成时间：%s；生成方式：tools/build_materials.py（difflib 统一 diff）" % NOW_TEXT,
        "# 说明：模板为 BOM 空白行；封存文件为 tester 盲判结论（通过/失败/无效/证据不足）。合成盲判不计入真实系统通过数。",
        "",
    ]
    if not BLIND_TEMPLATE.exists() or not BLIND_SEALED.exists():
        missing = [rel(p) for p in (BLIND_TEMPLATE, BLIND_SEALED) if not p.exists()]
        lines.append("缺少输入：%s；无法生成 diff。" % "、".join(missing))
        return "\n".join(lines)
    left = read_text(BLIND_TEMPLATE).splitlines()
    right = read_text(BLIND_SEALED).splitlines()
    diff = unified_diff_text(
        left,
        right,
        "task-packets/Y-首次判断.csv（空白模板，未修改）",
        "dsh/Y-首次判断.csv（封存盲判）",
    )
    adds = sum(1 for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++"))
    dels = sum(1 for l in diff.splitlines() if l.startswith("-") and not l.startswith("---"))
    lines.append("# 左 sha256：%s" % sha256_file(BLIND_TEMPLATE))
    lines.append("# 右 sha256：%s" % sha256_file(BLIND_SEALED))
    lines.append("# 差异统计：新增 %d 行 / 删除 %d 行" % (adds, dels))
    lines.append("=" * 72)
    lines.append(diff if diff else "（两份内容一致，无差异）")
    return "\n".join(lines)


def build_diff_02() -> str:
    lines = [
        "# 02 真实用例：设计 → 执行（%s）" % TASK_ID,
        "# 左：records/sprint-2/T2/dsh/Y-20261221/requirements/真实用例-design.csv（16 条设计）",
        "# 右：最终 真实用例.csv（tester 执行后的状态/实际/证据/缺陷/复测）",
        "# 生成时间：%s；生成方式：tools/build_materials.py（difflib 统一 diff）" % NOW_TEXT,
        "",
    ]
    final = find_final_csv()
    if not DESIGN_CSV.exists():
        lines.append("缺少输入：%s；无法生成 diff。" % rel(DESIGN_CSV))
        return "\n".join(lines)
    if final is None:
        lines.append("# 左 sha256：%s" % sha256_file(DESIGN_CSV))
        lines.append("# 右：待生成")
        lines.append("=" * 72)
        lines.append(PENDING_FINAL_CSV.rstrip("\n"))
        return "\n".join(lines)
    left = read_text(DESIGN_CSV).splitlines()
    right = read_text(final).splitlines()
    diff = unified_diff_text(
        left,
        right,
        "requirements/真实用例-design.csv（设计）",
        "真实用例.csv（最终执行）",
    )
    adds = sum(1 for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++"))
    dels = sum(1 for l in diff.splitlines() if l.startswith("-") and not l.startswith("---"))
    lines.append("# 左 sha256：%s" % sha256_file(DESIGN_CSV))
    lines.append("# 右 sha256：%s（%s）" % (sha256_file(final), rel(final)))
    lines.append("# 差异统计：新增 %d 行 / 删除 %d 行" % (adds, dels))
    lines.append("=" * 72)
    lines.append(diff if diff else "（设计与最终 CSV 内容一致，无差异）")
    return "\n".join(lines)


def parse_sha256_lines(text: str):
    items = {}
    order = []
    for raw in text.splitlines():
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        m = re.match(r"^([0-9a-f]{64})\s+\*?(.+)$", raw)
        if m:
            h, p = m.group(1), m.group(2).strip()
            if p not in items:
                order.append(p)
            items[p] = h
    return order, items


def build_diff_03() -> tuple:
    lines = [
        "# 03 保护文件哈希：前（logs/protected-before.sha256）→ 后（当前 sha256）（%s）" % TASK_ID,
        "# 生成时间：%s；生成方式：tools/build_materials.py 只读比对，不修改任何保护文件。"
        % NOW_TEXT,
        "# 列：文件 | before（基线） | after（当前） | 结论",
        "",
    ]
    if not PROTECTED_BEFORE.exists():
        lines.append("缺少基线：%s；无法比对。" % rel(PROTECTED_BEFORE))
        return "\n".join(lines), {"consistent": 0, "changed": 0, "missing": 0}
    order, before_map = parse_sha256_lines(read_text(PROTECTED_BEFORE))
    paths = list(PROTECTED_TARGETS) + [p for p in order if p not in PROTECTED_TARGETS]
    consistent = changed = missing = 0
    for path in paths:
        before = before_map.get(path)
        after = sha256_file(REPO_ROOT / path)
        if after is None:
            verdict = "缺失"
            missing += 1
        elif before is None:
            verdict = "before 未记录"
            changed += 1
        elif before == after:
            verdict = "一致（未变化）"
            consistent += 1
        else:
            verdict = "变化（需复核）"
            changed += 1
        lines.append("%s" % path)
        lines.append("  before: %s" % (before or "（未记录）"))
        lines.append("  after : %s" % (after or "（文件缺失）"))
        lines.append("  结论  : %s" % verdict)
    lines.append("")
    lines.append(
        "汇总：共 %d 项；一致 %d；变化/未记录 %d；缺失 %d。"
        % (len(paths), consistent, changed, missing)
    )
    if changed == 0 and missing == 0:
        lines.append("结论：保护文件（任务包、空白盲判模板、真实用例模板、功能测试计划、evidence_runner.py）未被修改，前后哈希一致。")
    else:
        lines.append("结论：存在变化或缺失项，需 PM 复核；保护文件不应被修改。")
    return "\n".join(lines), {"consistent": consistent, "changed": changed, "missing": missing}


def build_diff_04() -> tuple:
    lines = [
        "# 04 测试文件哈希：红态冻结值 vs 当前（%s）" % TASK_ID,
        "# 生成时间：%s；生成方式：tools/build_materials.py（只读 state.json 与 tests/ 当前 sha256）。" % NOW_TEXT,
        "# 列：文件 | state.json 的 test_hashes（red 冻结值） | 当前 tests/ sha256 | 结论",
        "",
    ]
    state, state_err = parse_state()
    frozen = state.get("test_hashes", {}) if isinstance(state.get("test_hashes"), dict) else {}
    lines.append("# state.json 阶段：%s；冻结记录：%s" % (state.get("stage", "未知") if not state_err else "不可读", "test_hashes 共 %d 项" % len(frozen) if frozen else "无"))
    lines.append("")
    consistent = changed = missing = 0
    names = list(TEST_FILES) + [n for n in frozen if n not in TEST_FILES]
    for name in names:
        before = frozen.get(name)
        after = sha256_file(Y_DIR / "tests" / name)
        if after is None:
            verdict = "缺失"
            missing += 1
        elif before is None:
            verdict = "state.json 未记录"
            changed += 1
        elif before == after:
            verdict = "一致（与 red 冻结值相同）"
            consistent += 1
        else:
            verdict = "变化（需复核）"
            changed += 1
        lines.append("tests/%s" % name)
        lines.append("  red 冻结: %s" % (before or "（未记录）"))
        lines.append("  当前    : %s" % (after or "（文件缺失）"))
        lines.append("  结论    : %s" % verdict)
    lines.append("")
    lines.append(
        "汇总：共 %d 项；一致 %d；变化/未记录 %d；缺失 %d。"
        % (len(names), consistent, changed, missing)
    )
    if changed == 0 and missing == 0:
        lines.append("结论：测试冻结后未修改（run_y_checks.py、test_y_gate.py 当前哈希与 red 冻结值一致）。")
        lines.append("说明：本文件只做哈希对照，不运行测试；绿态结果以 PM 运行 tests/run_y_checks.py 与门禁后的日志及 state.json 为准。")
    else:
        lines.append("结论：检测到测试文件哈希变化或缺失，需复核（不得将变化后的测试直接作为红绿对照依据）。")
    return "\n".join(lines), {"consistent": consistent, "changed": changed, "missing": missing}


# ---------------------------------------------------------------------------
# 会话导出.md（脱敏）
# ---------------------------------------------------------------------------
def sanitize(text: str) -> str:
    text = text.replace(str(REPO_ROOT), "<REPO_ROOT>")
    home = str(Path.home())
    if home and home != "/":
        text = text.replace(home, "<USER_HOME>")
    text = text.replace("/Users/xiewanzhi", "<USER_HOME>")
    for pattern, repl in SECRET_PATTERNS:
        text = pattern.sub(repl, text)
    return text


def build_session_export(dev_id) -> tuple:
    sessions = [
        ("lead（PM）", "sessions/lead.md", LEAD_SESSION_ID),
        ("requirements", "sessions/requirements-role.md", REQUIREMENTS_SESSION_ID),
        ("developer", "sessions/developer-role.md", dev_id or "（未从 sessions/developer-role.md 提取到）"),
        ("tester", "sessions/tester-role.md", TESTER_SESSION_ID),
    ]
    handoffs = sorted(HANDOFFS_DIR.glob("*.md")) if HANDOFFS_DIR.is_dir() else []
    lines = []
    add = lines.append
    add("# Y 线会话导出（脱敏）")
    add("")
    add("> **脱敏声明**：本文件由 `tools/build_materials.py` 从各角色自记会话日志（`sessions/*.md`）与交接（`handoffs/*.md`）聚合生成，已做脱敏处理：仓库/用户绝对路径前缀替换为 `<REPO_ROOT>`/`<USER_HOME>`，疑似密钥或 token（如 `sk-`、`Bearer`、`API_KEY`、`PASSWORD=` 等）替换为 `<REDACTED>`。导出**仅来自角色自记日志与交接**；未读取密钥、`.env`、`agent-team/.runtime`、`meterials` 或 X/INT 其他成员记录。")
    add("> 生成时间：%s；重复运行可覆盖更新（lead.md、最终 CSV 等补齐后由 PM 重跑）。" % NOW_TEXT)
    add("> 本导出为协作过程记录，不含真实系统执行输出；合成盲判（Y-01~Y-04）不计入真实系统通过数，真实通过数为 0，最终人工验收待确认。")
    add("")
    add("## 角色 DSH 会话ID")
    add("")
    add("| 角色 | DSH 会话ID |")
    add("| --- | --- |")
    add("| lead（PM） | `%s` |" % LEAD_SESSION_ID)
    add("| tester | `%s` |" % TESTER_SESSION_ID)
    add("| requirements | `%s` |" % REQUIREMENTS_SESSION_ID)
    add("| developer | %s |" % (("`%s`" % dev_id) if dev_id else "待写入 sessions/developer-role.md"))
    add("")
    missing_lead = not LEAD_SESSION.exists()
    for idx, (label, relpath, _sid) in enumerate(sessions, 1):
        add("## %d、%s（%s）" % (idx, label, relpath))
        add("")
        p = Y_DIR / relpath
        if not p.exists():
            if relpath == "sessions/lead.md":
                add("待 PM 写入（`sessions/lead.md` 尚不存在；补齐后重跑本脚本自动收录）。")
            else:
                add("（`%s` 尚不存在，待补；补齐后重跑本脚本自动收录。）" % relpath)
        else:
            body = sanitize(read_text(p)).strip()
            add(body if body else "（文件为空）")
        add("")
    add("## %d、交接（handoffs/*.md）" % (len(sessions) + 1))
    add("")
    if not handoffs:
        add("（`handoffs/` 下暂无 .md 交接文件。）")
    for hp in handoffs:
        add("### %s" % rel(hp))
        add("")
        body = sanitize(read_text(hp)).strip()
        add(body if body else "（文件为空）")
        add("")
    text = "\n".join(lines)
    # 兜底：确保不出现本机绝对路径前缀
    text = text.replace("/Users/xiewanzhi", "<USER_HOME>")
    return text, missing_lead


# ---------------------------------------------------------------------------
# 主流程
# ---------------------------------------------------------------------------
def main() -> int:
    notes = []
    dev_id = developer_session_id()

    # diff/01（先写 diff 与会话导出，最后写 README，使 README 产物索引状态准确）
    DIFF_DIR.mkdir(parents=True, exist_ok=True)
    write_text(DIFF_DIR / DIFF_NAMES[0], build_diff_01())
    notes.append("diff/%s：已生成（空白模板 → 封存盲判）" % DIFF_NAMES[0])

    # diff/02
    final = find_final_csv()
    write_text(DIFF_DIR / DIFF_NAMES[1], build_diff_02())
    if final is None:
        notes.append(
            "diff/%s：最终 真实用例.csv 尚未生成，已写待重建占位说明（不计为差异内容），待 tester 写出后重跑覆盖"
            % DIFF_NAMES[1]
        )
    else:
        notes.append("diff/%s：已生成（设计 → %s）" % (DIFF_NAMES[1], rel(final)))

    # diff/03
    d03, s03 = build_diff_03()
    write_text(DIFF_DIR / DIFF_NAMES[2], d03)
    notes.append(
        "diff/%s：保护文件一致 %d、变化/未记录 %d、缺失 %d"
        % (DIFF_NAMES[2], s03["consistent"], s03["changed"], s03["missing"])
    )

    # diff/04
    d04, s04 = build_diff_04()
    write_text(DIFF_DIR / DIFF_NAMES[3], d04)
    notes.append(
        "diff/%s：测试文件与 red 冻结值一致 %d、变化/未记录 %d、缺失 %d（%s）"
        % (
            DIFF_NAMES[3],
            s04["consistent"],
            s04["changed"],
            s04["missing"],
            "测试冻结后未修改" if s04["changed"] == 0 and s04["missing"] == 0 else "需复核",
        )
    )

    # 会话导出.md
    export_text, missing_lead = build_session_export(dev_id)
    write_text(Y_DIR / "会话导出.md", export_text)
    if "/Users/xiewanzhi" in export_text:
        print("[build_materials] 警告：会话导出.md 仍含本机绝对路径，请检查", file=sys.stderr)
    notes.append(
        "会话导出.md：已生成（脱敏；lead.md %s）" % ("待 PM 写入" if missing_lead else "已收录")
    )

    # README.md（最后生成，产物索引可反映本轮已生成的 diff/ 与会话导出.md）
    write_text(Y_DIR / "README.md", build_readme(dev_id))
    notes.insert(0, "README.md：已生成")

    # 状态提示
    state, state_err = parse_state()
    stage = state.get("stage", "未知") if not state_err else "state.json 不可读"
    if final is None:
        notes.append("提示：最终 真实用例.csv 尚未生成，待 tester 执行后重跑本脚本重建 diff/02、README 状态统计")
    if missing_lead:
        notes.append("提示：sessions/lead.md 尚不存在，会话导出中已写“待 PM 写入”，PM 补齐后重跑覆盖")
    if find_artifact("人工复核.md") is None:
        notes.append("提示：人工复核.md 尚未生成，最终人工验收待确认（README 已注明）")
    notes.append(
        "当前 runner 阶段：%s；真实通过数：%s；合成盲判不计入真实通过数；最终人工验收待确认"
        % (stage, "见最终 CSV" if final is not None else "0（无最终 CSV）")
    )

    print("[build_materials] %s 证据构建完成（%s）" % (TASK_ID, NOW_TEXT))
    for n in notes:
        print("- " + n)
    print("[build_materials] 退出码 0（构建完成；缺失产物已容错并在上述提示中标注待重建）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
