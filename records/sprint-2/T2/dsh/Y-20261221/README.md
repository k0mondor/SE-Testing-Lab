# Y-20261221 证据索引（S2-4号-Y-20261221）

> 任务ID：**S2-4号-Y-20261221**（任务包标题 S2-537762a-Y，Y 线独立 DSH）；仓库 SHA：`2da00ec5e85db2cc912efe17260424304b344fdb`。
> 生成方式：`python3 -B records/sprint-2/T2/dsh/Y-20261221/tools/build_materials.py`（仅标准库，可重复运行，覆盖生成；生成时间 2026-12-21 21:10:40 +08:00）。

## 1. 角色与 DSH 会话

| 角色 | 预设 | DSH 会话ID | 记录 |
| --- | --- | --- | --- |
| lead（PM） | 统筹 | `session-d26300c8-c601-4ab7-9cf8-1485462ca2b2` | `sessions/lead.md`（已存在） |
| tester | test-engineer | `6891ae12-fca3-4f5f-8ffa-18a325ddecfa` | `sessions/tester-role.md`（已存在） |
| requirements | requirements-analyst | `24adc7b2-1b20-45ae-826f-5565bb09aaab` | `sessions/requirements-role.md`（已存在） |
| developer | developer | `bfd63b47-7254-4c63-a5df-ff0a2892b71d` | `sessions/developer-role.md`（从该文件读取） |

## 2. 环境摘要

- 仿真服务/API 入口：无（probe：no simulation API/UI listener；3082 为 DSH Web GUI、5000 为 macOS ControlCenter）
- 工程师账号：无（probe：provided_in_allowed_inputs=no）
- 目标服务版本：无/未锁定（probe：provided_in_allowed_inputs=no）
- Docker：不可用（probe：failed to connect to the docker API）
- 环境记录：OS=Darwin 25.6.0 arm64；Python=Python 3.14.6；probe 仓库 SHA=2da00ec5e85db2cc912efe17260424304b344fdb
- 结论：当前环境不具备真实系统执行条件，16 条真实用例按阻塞处理，真实通过数=0；详见 `logs/env-probe.txt`。

## 3. Runner 阶段与红绿结果

- 当前阶段：**human-review**（state.json；runs=2，retries=0）
- 门禁命令：`python3 -B -m unittest discover -s records/sprint-2/T2/dsh/Y-20261221/tests -p test_y_gate.py -v`
- 红态（red）首轮：Ran 26 tests，FAILED（failures=15）；无 ERROR。
- 绿态已通过：run 2，exit=0，Ran 26 tests OK（无 ERROR），stage=human-review，runs=2，retries=0。
- 口径说明：真实系统 16 条仍阻塞、真实通过数=0（门禁通过仅代表交付物/证据完整性，不代表真实系统用例通过）；合成盲判 Y-01~Y-04 不计入真实通过数。
- 人工复核：runner 处于 human-review（人工复核中）；待人工确认后进入 ready-for-human/finalized，最终人工验收以 `人工复核.md` 与用户确认为准。

## 4. 真实用例状态统计

- 最终 `真实用例.csv`：`records/sprint-2/T2/dsh/Y-20261221/真实用例.csv`（共 16 条）
- 执行状态统计：阻塞 16
- 真实系统通过数：**0**（合成盲判不计入）。

## 5. 产物索引与用途

| 产物 | 用途 | 状态 |
| --- | --- | --- |
| `records/sprint-2/T2/dsh/task-packets/Y.md` | 任务包（只读） | 已存在 |
| `records/sprint-2/T2/dsh/task-packets/真实用例模板.csv` | 最终 CSV 表头模板（只读、未修改） | 已存在 |
| `records/sprint-2/T2/dsh/task-packets/Y-首次判断.csv` | 盲判空白模板（只读、未修改） | 已存在 |
| `records/sprint-2/T2/dsh/Y-首次判断.csv` | 封存盲判（Y-01~Y-04） | 已存在 |
| `first-output/` | 盲判封存副本、seal.sha256、封存说明 | 已存在 |
| `requirements/真实用例-design.csv` | 16 条真实用例设计（Y-R-01~Y-R-16） | 已存在 |
| `requirements/用例设计说明.md` | 独立预期、公式、边界假设与锁定约定 | 已存在 |
| `真实用例.csv` | 最终执行结果（执行状态、原始证据、缺陷ID、复测） | 已存在 |
| `diff/01-首次判断-模板到封存.diff` | 空白模板 → 封存盲判统一 diff | 已存在 |
| `diff/02-真实用例-设计到执行.diff` | 设计 → 最终执行 CSV 统一 diff（未生成时写明待重建） | 已存在 |
| `diff/03-保护文件哈希-前后.txt` | 保护文件 before/after 哈希对照 | 已存在 |
| `diff/04-测试文件哈希-红绿对照.txt` | state.json 冻结测试哈希 vs 当前哈希 | 已存在 |
| `会话导出.md` | 四角色会话与交接的脱敏聚合 | 已存在 |
| `人工复核.md` | 最终人工验收（复核/合成/阻塞） | 已存在 |
| `logs/env-probe.txt` | 环境探测原始输出 | 已存在 |
| `logs/protected-before.sha256` | 保护文件基线哈希 | 已存在 |
| `logs/runnable-checks.json/.stdout.txt/.stderr.txt/.exit.txt、logs/check-commands.tsv` | 本地可运行检查与命令记录（PM 运行后生成） | 已存在 |
| `01-red.stderr.txt` | red 首轮门禁原始输出 | 已存在 |
| `state.json、events.jsonl` | runner 状态与事件记录 | 已存在 |
| `tests/run_y_checks.py、tests/test_y_gate.py` | 冻结的本地可运行检查与门禁脚本 | 已存在 |
| `sessions/lead.md、requirements-role.md、developer-role.md、tester-role.md` | 四角色会话记录 | 已存在 |
| `handoffs/tester-blind.md、requirements.md、developer.md、tester-execution.md` | 各角色交接 | 已存在 |
| `tools/build_materials.py` | 本证据构建脚本 | 已存在 |

## 6. 验收口径与待确认项

- 合成盲判（Y-01~Y-04）仅用于首次判断封存，**不计入真实系统通过数**；真实系统 16 条用例均阻塞，真实通过数=0（无仿真服务/API 入口、无工程师账号、无目标服务版本、Docker 不可用）。
- 真实用例状态以最终 `真实用例.csv` 为准（见 §4）。
- 最终人工验收：**待确认**（`人工复核.md` 已生成，待人工确认；由 PM/人工复核确认后更新）。
- 脱敏会话聚合见 `会话导出.md`；本索引与 diff 只读显式路径生成，不含密钥、`.env`、`agent-team/.runtime`、`meterials` 内容。
