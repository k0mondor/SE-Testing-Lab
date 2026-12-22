# INT 报告 · S2-4号-INT-20261222

- 任务：同学4 Sprint 2 T2 · INT 线独立 DSH（R10/T10）
- 日期：2026-12-22（Asia/Shanghai）
- 版本：分支 `test/26-functional-sprint2`，HEAD `090deff7a42f4bfe006a89139312aa722c64fa4d`；契约 G0 v2 `docs/simulation-contract-v2.md`
- 环境：macOS；Python 3.14.6；Node v24.23.0；Docker daemon 未运行；`java` 无法定位运行时、`mvn` 缺失；8080/8081/3000/5173 连接拒绝，无 Core/DB/仿真进程与账号令牌
- 结论：**真实系统执行环境不可用，真实用例 25 阻塞、1 未执行，通过 0、失败 0、缺陷观察 0，复测不适用；工装与合成自检已通过，但不计入系统通过数。**

## 1. 角色与会话

| 角色 | 预设 | 会话 ID | 脱敏会话记录 |
|---|---|---|---|
| lead（PM） | root | `session-6ca490f6-6e0e-48b1-8dfe-29236ccf667d` | `sessions/lead.md`、`sessions/lead-tool-calls.jsonl` |
| requirements-role | requirements-analyst | `d003402f-c2d8-4355-9818-52750076b584` | `sessions/requirements-role.md` 等 |
| developer-role | developer | `b301e434-1e11-4e17-9a90-da844908370a` | `sessions/developer-role.md` 等 |
| tester-role | test-engineer | `1bdfb582-6c68-43b1-8f73-c2ecd421c06f` | `sessions/tester-role.md` 等 |

会话记录为角色自记录脱敏转录（工具调用/输入/输出/交接），未读取 `agent-team/.runtime`，不声称 DSH 原生导出；四角色 ID 见 `sessions/session-ids.json`。

## 2. 输入与范围

- 仅读取任务允许的现有输入：`task-packets/INT.md`、空白判断模板、真实用例模板、`agent-team/evidence_runner.py`、`docs/team-plan/05-functional-testing.md`、`docs/simulation-contract-v2.md`；实现/执行阶段另读本任务产出的 requirements、harness README 与交接文件。
- 未读取 X/Y 结论、其他成员 DSH、`INT-20261221-blocked`、密钥、`.env`、`agent-team/.runtime`；未修改 `meterials`（仅目录名探测）、`app/`、`task-packets` 模板；未提交或推送 Git。
- 证据根：`records/sprint-2/T2/dsh/INT-20261222/`；根 `records/sprint-2/T2/dsh/INT-首次判断.csv` 为任务要求的判断副本。

## 3. 首次盲判（先封存，合成材料不计系统通过）

tester 在本任务需求与真实测试设计前，仅据白名单输入对 INT-01～INT-04 独立判断并封存：

| ID | 判断 | 理由摘要 |
|---|---|---|
| INT-01 | 通过 | 契约§3：受理后总时限 5 秒覆盖完整正文，超时 504 `SIMULATION_TIMEOUT` 并写同码失败历史；失败记录无结果 |
| INT-02 | 失败 | 契约§3：入口倍率错误 400 `INVALID_INPUT` 且不写历史；观察称新增失败历史 |
| INT-03 | 失败 | 契约§1/§4：列表/详情须同时限制 `tenantId` 与 `userId`；同租户他人详情应为 404 `HISTORY_NOT_FOUND`，观察为 200 |
| INT-04 | 通过 | 契约§4：异租户与不存在记录均返回 404 `HISTORY_NOT_FOUND` 且提示统一，观察响应等价 |

- 根判断 CSV 与 `first-output/INT-首次判断.csv` 字节一致，SHA-256 `d50be342…e2df26`；模板 `d2159d8a…` 未变；封存见 `first-output/SEALED.txt`（2026-12-22T07:38:26Z）。
- INT-02/03 的“失败”是合成观察的纸面判断，不是真实系统缺陷，也不计入真实通过/失败数。

## 4. 需求与测试设计

- `requirements/requirements.md`：8 条需求（R1–R8，194 汉字），覆盖角色权限、入口零写入、受理后成功/失败落库、列表/详情/分页/排序、同租户/异租户隔离、换号、停服/恢复/重启、真实证据与阻塞。
- `requirements/role-decisions.csv`：匿名、系统管理员、租户管理员、普通用户、同租户 A/B、异租户 C 共 7 类角色 × 三接口，明确 401/403/200/404、是否落库，与契约一致。
- `requirements/test-design.md`：等价类与边界、状态转换、故障注入（慢正文 504 与拒绝 503、下游 422/502/500/503/504）、独立预期（数值表/容差、排序、计数、404 等价）、停止条件与证据口径。

## 5. 工装 TDD 与合成自检（仅工装范围）

- 新增 `harness/int_harness.py`（仅标准库，2525 行）：回环合成参考桩 + 25 项稳定检查 + 22 个命名变异 + `--selfcheck` + `--real`。真实模式默认 `REAL_TOTAL_TIMEOUT=5.0`、`REAL_CONNECT_TIMEOUT=2.0`；缺配置/目标不可达时 25 项全“阻塞”、退出码非 0。
- 测试 `harness/tests/test_int_harness.py`（693 行）先冻结：lead 复核后提出严格响应键集、默认时限常量、UUID 大写等价 3 项修订，差异 `changes/developer-tests-v1-to-v2.diff`（+33/-0）。
- 门槛证据：`init` → `requirements` → `red` → `confirm-red` → `green` → 3 次 `deliver` → `finalize` 均成功；`red` 测试退出 1（`ModuleNotFoundError: int_harness`，真实功能未实现），`green` 测试退出 0（`Ran 10 tests`、`OK`；runner 记 22.763s，unittest 记 22.643s）；`retries=0`、`runs=2`；测试冻结哈希 `611fa8e3…4d49`；实现哈希 `d21763a3…9f6b`。
- 合成自检（lead 复跑）：参考桩 25/25 通过、22/22 变异被预期检查集合精确命中；`mode/label=synthetic_selfcheck`、`counts_as_real=false`。**只证明工装断言能检出这些合成偏离，不计入真实系统通过数。**
- 真实模式边界：即使目标可用，仅 11 项可自动执行，14 项需下游调用计数/故障注入/固定数据集/重启等外部证据而固定标阻塞；令牌获取不在工装范围。

## 6. 真实用例与执行结果

- `real-cases.csv`：26 条、14 列（模板 12 列 + `前置条件,操作`）；去重 ID 26 个互不重复；任务 ID 统一。
- 覆盖：角色权限 01–04、正常数值 05–06、入口拒绝零写入 07–08、历史列表/详情 09–12、分页首末页/越界/非法/同毫秒排序 13–16、同租户/异租户隔离 17–18、换号 API/浏览器 19–20、慢正文/拒连/停服/下游映射/恢复重试/重启 21–26。
- **执行状态：阻塞 25（API/环境类）、未执行 1（INT22-20 浏览器换号）、通过 0、失败 0；缺陷 ID=无，复测=不适用。**
- 环境证据：`real-run/readiness/`（Java 运行时不可定位、mvn 缺失、Docker daemon 不可达、候选端口全部连接拒绝、无 DB/应用进程、无账号令牌）；`real-run/real-missing-config.json` 与 `real-run/real-unreachable.json` 两次真实模式运行均退出码 1、`total=25/通过0/失败0/阻塞25`、`counts_as_real=true`、`synthetic_selfcheck_counted=false`，未产生真实业务响应。
- 静态契约检查 10 tests OK（`real-run/readiness/13-static-contract.stdout.txt`）仅作版本/声明补充，**不计入系统通过数**。
- 定稿 SHA-256 `ab98e4b2…c44d`；草稿保留，差异 `changes/real-cases-v1-to-final.diff`（填写实际/状态/证据/缺陷/复测并统一“隔离实例就绪”措辞）。

## 7. 修改差异

- 测试修订：`changes/developer-tests-v1-to-v2.diff`、v1 快照 `changes/developer-tests-v1.py`（lead 复核补充严格键集、5s/2s 常量、UUID 大小写）。
- 实现新增：`changes/harness-implementation-add.diff`（`int_harness.py`、`harness/README.md`）。
- 真实用例定稿：`changes/real-cases-v1-to-final.diff`。
- 未修改产品代码、`meterials`、模板、首判与 `first-output`；未提交/推送 Git。

## 8. 人工复核与证据索引

- `manual-review.md`：lead 对首判封存、需求/角色表、TDD 门槛、真实用例草稿→定稿、环境阻塞、范围合规逐项复核；结论为接受归档，真实系统仍阻塞。
- 关键证据：`first-output/`（首判+封存哈希）、`requirements/`、`harness/`、`real-cases.csv`、`real-run/`（就绪探测、两次真实模式命令/退出码/stdout/stderr/JSON、README）、`handoffs/`（4 份交接原文）、`sessions/`（四角色会话 ID、工具调用、脱敏导出）、`changes/`、`logs/`（命令与 runner 输出）、`state.json`/`events.jsonl`/`report.md`（evidence_runner 事件与运行报告）。
- evidence_runner：`stage=ready-for-human`、`finalized=true`；交付 requirements 8 文件、developer 12 文件、tester 35 文件，哈希已校验。runner 仅覆盖工装门槛与显式交接，不等同 DSH 硬隔离，也不代表真实系统通过。

## 9. 未验证范围与下一步

- 未验证：真实角色的 401/403/200/404 行为、真实列表/详情/分页/排序、同租户/异租户隔离、换号清缓存、慢正文 504 与拒连 503、停服失败落库与旧历史可读、下游 422/502/500/503/504 映射、恢复重试、重启持久化；浏览器页面项未执行。
- 下一步：准备隔离实例、四类账号与令牌、下游故障注入、页面构建/浏览器自动化后，按 `real-cases.csv` 执行并补真实证据、缺陷与复测；在此之前真实通过数保持 0。
