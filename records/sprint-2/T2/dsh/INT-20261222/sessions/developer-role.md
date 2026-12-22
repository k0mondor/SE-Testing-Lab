# developer-role 会话记录（S2-4号-INT-20261222）

- 会话ID：b301e434-1e11-4e17-9a90-da844908370a
- 角色：developer（agent_preset=developer，独立 DSH）
- 任务：同学4 Sprint 2 T2 INT 线；按两段式 TDD，本文件分轮追加。
- Git：未提交、未推送；未修改 meterials / task-packets / requirements / first-output / 根判断 CSV。

## 第 1 轮（2026-12-22，只写验收测试，不写实现）

### 输入（仅白名单）
task-packets/INT.md、task-packets/真实用例模板.csv、agent-team/evidence_runner.py、
docs/team-plan/05-functional-testing.md、docs/simulation-contract-v2.md、
本任务 requirements/{requirements.md,test-design.md,role-decisions.csv}、
handoffs/requirements-to-developer.txt。
未读取 first-output/、根 INT-首次判断.csv、real-run/、X/Y 结论、其他成员 DSH、
INT-20261221-blocked、密钥、.env、agent-team/.runtime、meterials。

### 本轮产出
- `harness/tests/test_int_harness.py`（660 行，8 个测试方法，仅标准库，离线）。
- `logs/developer-red-preview.{cmd.txt,exit,stdout.txt,stderr.txt}`。
- `changes/developer-tests-add.diff`（`diff -u /dev/null`，+660 行，未提交）。
- `changes/README.md`（范围/理由/尚未实现）。
- `sessions/developer-role-session-id.txt`、本文件、`developer-role-tool-calls.jsonl`。
- 未创建 `harness/int_harness.py`；未运行 evidence_runner；未写 README。

### 验收测试冻结的设计（下一段实现须匹配；红后测试不再改）
测试方法：ReferenceStubAccessTest(1)、ReferenceStubHistoryTest(1)、ReferenceStubFaultTest(1)、
SyntheticSelfcheckTest(3)、RealModeBlockingTest(2)。

**25 个稳定检查 ID（顺序固定，`int_harness.CHECK_IDS`）**
1. auth_anonymous_401
2. auth_system_admin_403
3. auth_tenant_admin_403
4. auth_regular_user_403
5. auth_engineer_allowed
6. entry_invalid_multiplier_rejected
7. entry_other_validation_rejected
8. run_multiplier_1_25_values
9. run_multiplier_1_0_values
10. history_success_semantics
11. history_failure_semantics
12. history_uuid_detail_rules
13. history_pagination_bounds
14. history_pagination_invalid
15. history_same_millisecond_order
16. isolation_same_tenant_read
17. isolation_same_tenant_list
18. isolation_cross_tenant_read_equivalence
19. isolation_cross_tenant_counts
20. isolation_account_switch
21. fault_slow_body_timeout
22. fault_connection_refused
23. fault_downstream_mapping
24. fault_recovery_retry
25. restart_persistence

**22 个命名变异 → 必须命中的检查 ID（精确集合）**
- allow_anonymous → auth_anonymous_401
- allow_admin → auth_system_admin_403, auth_tenant_admin_403
- allow_regular_user → auth_regular_user_403
- invalid_multiplier_persists → entry_invalid_multiplier_rejected
- entry_rejection_calls_downstream → entry_invalid_multiplier_rejected, entry_other_validation_rejected
- timeout_no_failure_history → fault_slow_body_timeout
- connection_refused_maps_504 → fault_connection_refused, fault_recovery_retry
- same_tenant_read_allowed → isolation_same_tenant_read
- same_tenant_list_leaks → isolation_same_tenant_list
- cross_tenant_response_differs → isolation_cross_tenant_read_equivalence
- cross_tenant_count_leaks → isolation_cross_tenant_counts, isolation_account_switch
- pagination_out_of_range_returns_data → history_pagination_bounds
- pagination_sort_reversed → history_same_millisecond_order
- pagination_invalid_accepted → history_pagination_invalid
- list_includes_result → history_success_semantics
- failure_detail_includes_result → history_failure_semantics
- uuid_format_not_400 → history_uuid_detail_rules
- downstream_500_mis_mapped → fault_downstream_mapping
- recovery_retry_no_new_record → fault_recovery_retry
- restart_loses_history → restart_persistence
- multiplier_calculation_wrong → run_multiplier_1_25_values
- default_multiplier_wrong → run_multiplier_1_0_values

**冻结的 API/结构**
- `CHECK_IDS`（tuple，25）、`MUTATION_NAMES`（tuple，22，顺序同上）、`run_selfcheck()`。
- `run_selfcheck()` 报告：`mode/label="synthetic_selfcheck"`、`counts_as_real=False`、`all_passed`、
  `reference{label,counts_as_real,passed,total,passed_count,failed_ids,checks[{id,status,detail}]}`、
  `mutants[{name,label,counts_as_real,description,killed,hit_ids,expected_hit_ids,missed_expected_ids,unexpected_hit_ids}]`、
  `mutants_total/mutants_killed`（status 用 通过/失败/阻塞）。
- `SyntheticEnvironment`：`start/close/base_url/tokens{A,B,C,system_admin,tenant_admin,user}/
  downstream_calls/set_downstream_mode("slow_body"|"error_422")/stop_downstream/start_downstream/restart_sut`。
- 真实模式 CLI：`python3 int_harness.py --real --result-file PATH`；结果
  `mode="real"、label="real"、counts_as_real=True、synthetic_selfcheck_counted=False、
  blocked_reason、checks[{id,status="阻塞",detail}]、summary{total,通过,失败,阻塞}`；
  缺 `INT_BASE_URL`/6 个令牌或目标不可达时全部阻塞、退出码非 0、仍写结果文件。

**真实模式环境变量**：`INT_BASE_URL`、`INT_TOKEN_A`、`INT_TOKEN_B`、`INT_TOKEN_C`、
`INT_TOKEN_SYSTEM_ADMIN`、`INT_TOKEN_TENANT_ADMIN`、`INT_TOKEN_USER`。

### Red 预览（本段只验证测试因实现缺失而失败）
- 命令：`cd harness && python3 -B -m unittest discover -s tests -v`
- 退出码：1；stdout 空；stderr：`ImportError: Failed to import test module: test_int_harness`
  → `ModuleNotFoundError: No module named 'int_harness'`（`Ran 1 test ... FAILED (errors=1)`）。
- 结论：测试本身语法通过，失败原因仅为 `harness/int_harness.py` 尚未实现；符合预期 red。
- 证据：`logs/developer-red-preview.*`（未运行 evidence_runner，red 由 lead 执行）。

### 待下一段
- 等 lead 确认 red 后最小实现 `harness/int_harness.py`（仅标准库；合成回环桩 + 检查 + 22 变异自检 + 真实模式），
  不改本测试文件；再跑测试至绿并补 `harness/README.md`。
- 合成模式时序按契约语义缩放（慢正文立即验证 504、不等待 5 秒）；真实模式仍按契约 2s/5s 时限口径，环境不满足即阻塞。

## 第 1 轮修订（lead 复核后，v1 → v2；仍未写实现）

- 触发：lead 复核测试（未跑 red）提出 3 点补充；只改测试，不写实现、不跑 evidence_runner。
- 版本：v1 660 行 / 8 方法，sha256 f5d45ec61a04eae31805e508091455c4eb658d6dbbba979e84c8693b4b79a636；
  v2 693 行 / 10 方法，sha256 611fa8e3a4e1afab66f03dd15f532453a19f2213e60b1a8bde0324848f1a4d49。
- 保留与差异：`changes/developer-tests-v1.py`（v1 快照）、
  `changes/developer-tests-v1-to-v2.diff`（diff -u，+33/-0，不提交 Git）；
  `changes/developer-tests-add.diff` 已按 v2 重生成；`changes/README.md` 记录理由。
- 修订内容与理由：
  1. 成功响应严格键集：`assert_contract_values()` 断言顶层恰为
     {runId,caseId,loadFactor,converged,buses,lines}，bus 每项 {id,voltagePu}，line 每项
     {id,loadingPercent}；该助手用于 1.25 成功、失败测试的首次/重试成功与详情 result 等价校验，
     防止多余/内部字段泄漏。
  2. 真实默认时限：冻结常量 `int_harness.REAL_TOTAL_TIMEOUT = 5.0`、
     `int_harness.REAL_CONNECT_TIMEOUT = 2.0`；RealModeBlockingTest 与 SyntheticSelfcheckTest
     （run_selfcheck 之后）各断言一次，合成自检缩放不得改真实默认。
  3. UUID 大小写：A 的成功详情用 runId.upper() 查询仍 200 且响应与规范小写查询深等（契约 §4）。
- 测试方法增至 10：SyntheticSelfcheckTest 增 `test_selfcheck_does_not_scale_real_mode_timeouts`；
  RealModeBlockingTest 增 `test_real_mode_timeout_defaults_match_contract`。
- 红预览已按 v2 重跑：同命令，exit=1，仍为 `ModuleNotFoundError: No module named 'int_harness'`
  （stderr 已更新到 `logs/developer-red-preview.*`；未运行 evidence_runner）。
- 下一段实现提示：自检中 `history_uuid_detail_rules` 需含大写 UUID 查询；成功/数值/详情类自检
  需断言严格键集；真实模式使用上述两个常量作为默认时限（2.0/5.0），合成模式可另设缩放值。

## 第 2 轮（实现段，2026-12-22）：最小实现满足冻结测试并本地跑绿

- 触发：lead 核实 red 并 confirm-red；测试文件冻结（sha256 611fa8e3…，实现段未再改）。
- 本地 run 中测试文件哈希核验：611fa8e3a4e1afab66f03dd15f532453a19f2213e60b1a8bde0324848f1a4d49（与冻结值一致）。
- 本轮产出：
  - `harness/int_harness.py`：2525 行，sha256 d21763a3b537cfda60d55337f0c9072c93a658b7ada026cd270dbedffcac9f6b。
  - `harness/README.md`：103 行，sha256 287e026e5606769c8f9b0cd280d2cb1b83766bae08834d1bd49f74b19acf8671。
  - `changes/harness-implementation-add.diff`（两个新增文件，diff -u /dev/null，未提交 Git）。
  - `logs/developer-green-local.{cmd.txt,exit,stdout.txt,stderr.txt}`；`logs/developer-real-smoke.{txt,err.txt}`。
  - `handoffs/developer-to-tester.txt`（99 字，≤100）；`changes/README.md` 已更新。
  - 未运行 evidence_runner（官方 green 由 lead 跑）；未提交/推送 Git；未读 first-output/根首判等禁读路径。
- 实现结构：仅标准库；in-process 回环参考桩（127.0.0.1 随机端口）+ 可注入故障的下游求解替身
  （success/slow_body/error_422/502/500/503/504/invalid_body，可停服/恢复）；每检查项、每变异新建
  独立环境与临时历史文件；种子数据用固定时间戳/runId；25 检查 ID、22 变异顺序与命中集合与冻结测试一致。
- 关键实现口径：
  - 入口/鉴权/校验顺序与契约一致；4096 字节受理、4097→413、媒体→415、重复键/尾随/额外字段→400；
    受理先生成 runId+UTC 毫秒时间再调下游，无重试；下游按契约映射并同步落库；
    列表/详情投影无归属字段、成功列表无 result、失败详情无 result、errorCode=status；
    排序 (createdAt,runId) 降序；越界页空且保留真实计数；404 统一“历史记录不存在”。
  - 变异通过单开关注入参考桩/下游，22 个变异定向触发；`run_selfcheck()` 报告
    `mode/label="synthetic_selfcheck"`、`counts_as_real=false`，参考项与每个变异项均带标签。
  - 真实默认时限常量 `REAL_TOTAL_TIMEOUT=5.0`、`REAL_CONNECT_TIMEOUT=2.0`；合成缩放
    `SYNTHETIC_TOTAL_TIMEOUT=0.4`、`SYNTHETIC_CONNECT_TIMEOUT=0.3`、慢正文 1.2s，仅合成环境使用。
  - 真实模式：预检配置齐全 + 3s 探测 `GET /api/simulation/history?page=0&pageSize=1`；
    缺配置/连接失败/探测 401/403 → 25 项全阻塞、exit 1（与冻结测试一致）。
- 本地 red/green（非 evidence_runner）：
  - 首轮跑：exit 0，`Ran 10 tests in 75.331s`、OK（全部一次通过）；因 75s 距 120s 上限余量小，
    将合成 HTTP 服务 `serve_forever` 轮询 0.05s→0.005s（环境 close 0.10s→0.01s），自检 71s→20s，
    未改测试/未改语义。
  - 最终 green：`cd harness && python3 -B -m unittest discover -s tests -v`，exit=0，
    `Ran 10 tests in 22.870s` / `OK`；stdout 为空，stderr 为 unittest 输出（含 frozen 测试的
    若干 ResourceWarning，来自测试内 urllib HTTPError 清理，不影响断言）。证据见
    `logs/developer-green-local.*`；总时长约 23s（runner 限 120s）。
- 真实模式真实 HTTP 冒烟（非验收测试）：进程内起合成参考桩，子进程以 `INT_BASE_URL=桩地址` +
  6 个 `INT_TOKEN_*` 跑 `python3 -B int_harness.py --real --result-file …`：
  exit=1；summary {total:25, 通过:11, 失败:0, 阻塞:14}；`mode/label="real"`、
  `counts_as_real=true`、`synthetic_selfcheck_counted=false`；下游替身实际收到 21 次调用。
  自动通过的 11 项：auth_engineer_allowed、run_multiplier_1_25_values、run_multiplier_1_0_values、
  history_success_semantics、history_uuid_detail_rules、history_pagination_invalid、5 项隔离。
  阻塞 14 项（需下游调用观测/故障注入/空历史固定数据集/停服恢复/重启）：4 项角色拒绝、
  2 项入口拒绝、history_failure_semantics、history_pagination_bounds、history_same_millisecond_order、
  fault_* ×4、restart_persistence。真实目标通常 exit 1（阻塞≠失败≠通过），逐项状态+summary 留证；
  阻塞项需 tester 在隔离实例用外部证据另测。证据：`logs/developer-real-smoke.txt`。
- 调整记录（仅实现，测试冻结）：初版真实模式 `history_pagination_bounds` 在已有历史的账号上失败，
  已改为真实模式直接阻塞（需空账号历史+固定种子）；清理两处未用变量与无效断言。
- handoff 原文（99 字）：`INT工装harness/int_harness.py：--selfcheck合成不计通过；--real需INT_BASE_URL+6令牌，真实发HTTP，缺配置/不可达阻塞；取令牌见README。`
- 待后续：lead 跑官方 green（evidence_runner，命令同本地）；tester 真实执行由 tester/lead 继续，
  本角色不继续做真实执行。
