# DSH 会话导出 · R11/R12需求与证据核对

- 任务 ID：`B3-DSH-20261219`
- 主会话/子会话 ID：`32f7d347-711e-4be2-922b-c44683023d6c`
- Agent 预设：`requirements-analyst`
- 父会话：`session-2505f366-057f-479d-9c86-e4bfb7a6e9a3`
- 子角色标签：R11/R12需求与证据核对
- 模型：`deepseek-flash`；推理等级：`high`
- 工作目录：`/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab`
- 来源：DSH `session.v4.jsonl.zstd`。
- 导出范围：实际用户/父 Agent 消息、助手可见正文、工具调用参数和工具实际结果。
- 已排除：模型内部 reasoning/思考、传输握手、轮询/用量事件、系统提示和凭证。

## 用户 / 父 Agent 输入

你是 requirements 角色（requirements-analyst），负责任务 B3-DSH-20261219 的只读需求/证据核对。工作目录：/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab。共享任务为 task-1：先 team_task_get 读取，再用当前 revision claim，完成后 complete。

约束：仅只读任务相关文件，不扫描全仓；不得修改源码、测试、docs、配置、旧记录；不测试、不运行 Maven、不调用 runner；不读/输出密钥、密码、令牌、/private/tmp 账号文件；允许写入仅 records/sprint-3/B3/20261219-sprint3/dsh/，但你本角色不需要写文件，请直接在最终交接返回结论。

依据文档（按需读取）：docs/sprint-3-simulation.md、docs/simulation-contract-v2.md、docs/team-plan/03-backend.md、docs/backend-sprint3.md。
实现（按需核对）：SimulationLoad.java、SimulationHistoryRecord.java、SimulationController.java、SimulationHistoryController.java、SimulationHistoryService.java、JdbcSimulationHistoryDao.java、V4_4_3_0Migration.java、schema-entities.sql、upgrade/lts/4.4.3.0/schema_update.sql。
父证据目录：records/sprint-3/B3/20261219-sprint3/，用户声称含 README.md，但当前目录列表未见 README.md，请核实并在交接指出该证据缺失或位置问题。证据文件包括 red.txt、http-verification.txt、http-evidence.json、fresh-schema.txt、upgrade-before.txt、upgrade-migration.txt、upgraded-schema.txt、upgrade-retry.txt、database-constraints.txt、stored-history.txt、module-tests.txt、registered-java-suite.txt。

核对范围（R11/R12 后端）：two-bus 兼容、three-bus 输入范围/双负荷、只转发规范字段、buses/lines 严格验证、成功/失败快照、旧历史兼容、空库/升级/幂等、权限隔离。将每条需求映射到实现位置和父证据；指出需求级缺项、草案“未知模型400”与 G0“404”的冲突、官方 S1 未合入的边界。不要把父证据当作你独立复跑，也不要把草案/未合入内容写成已验收。

最终交接简洁（结论、缺项/冲突及依据路径、未验证边界），保留具体文件路径/证据名。确认已 complete task-1 后结束。

Your final answer is delivered automatically if your parent is still online. Include the result and relevant evidence in that answer; the parent does not receive your full transcript, tool output, or reasoning. If your last action is a message to your parent, the completion notice omits your final answer; include the result and relevant evidence in that message.

## 用户 / 父 Agent 输入

<system-reminder>
The following information describes your current session:

Current working directory: "/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab".

Current DSH file policy: workspace-write. Any available operation enforced by the DSH file sandbox may modify files under the session workspace: "/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab". Some platform temporary areas may also be writable.

Approval prompts are disabled in this session: actions that require approval are rejected automatically — do not request sandbox escalation (do not set `sandbox_permissions`).

You are a subagent delegated by agent "lead".
Your name is "requirements".
The root agent of your collaboration tree is "lead".

To message other agents, use send_message({ agent: "<agent-name>", message: "..." }).
Use list_agents({}) to find your collaborator agents and their names.

You are a delegated subagent: your permission scope was fixed when you were started and cannot be widened from inside this session — operations that require approval are rejected automatically. When the task needs access beyond that scope, do not retry the denied operation; state the limitation in your reply so the delegating agent can handle it.

Current DeepSeek Harness implementation checkout: "/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/agent-team/.runtime/".

Current DeepSeek Harness Web GUI URL: "http://127.0.0.1:3080".
</system-reminder>

## 用户 / 父 Agent 输入

Time sampled while preparing turn 1, step 1: 2026-12-19T15:34:38+08:00[Asia/Shanghai]
Browser time zone for this request: unavailable. Ask the user to clarify otherwise-unqualified dates and times.
Elapsed since the preceding model-visible message: unavailable.

## 工具调用 · `team_task_get`

调用 ID：`call_00_YYyPSOf37GWaGqQMwmz94800`

```text
{
  "task_id": "task-1"
}
```

### 实际结果 · `team_task_get` · `call_00_YYyPSOf37GWaGqQMwmz94800`

```text
{"id":"task-1","revision":1,"subject":"R11/R12 需求范围与父证据核对","description":"只读核对 Issue #42 Sprint 3 多算例后端 R11/R12：two-bus 兼容、three-bus 输入范围/双负荷、仅转发规范字段、buses/lines 严格验证、成功失败快照、旧历史兼容、空库/升级/幂等、权限隔离。依据 docs/sprint-3-simulation.md、docs/simulation-contract-v2.md、docs/team-plan/03-backend.md、docs/backend-sprint3.md；映射相关实现与 records/sprint-3/B3/20261219-sprint3/ 父证据。指出需求级缺项、草案未知模型400与G0 404冲突、官方S1未合入边界。不编辑、不测试、不读密钥、不写文件。最终返回简洁交接：结论、缺项/风险、证据路径、未验证范围。","status":"pending","blockedBy":[],"writeScopes":[],"ready":true,"writeScopeWarnings":[]}
```

## 工具调用 · `team_task_update`

调用 ID：`call_00_ET_Tb2CuOds1vyrp5P1uojJ9935`

```text
{
  "task_id": "task-1",
  "expected_revision": 1,
  "action": "claim"
}
```

### 实际结果 · `team_task_update` · `call_00_ET_Tb2CuOds1vyrp5P1uojJ9935`

```text
{"id":"task-1","revision":2,"subject":"R11/R12 需求范围与父证据核对","description":"只读核对 Issue #42 Sprint 3 多算例后端 R11/R12：two-bus 兼容、three-bus 输入范围/双负荷、仅转发规范字段、buses/lines 严格验证、成功失败快照、旧历史兼容、空库/升级/幂等、权限隔离。依据 docs/sprint-3-simulation.md、docs/simulation-contract-v2.md、docs/team-plan/03-backend.md、docs/backend-sprint3.md；映射相关实现与 records/sprint-3/B3/20261219-sprint3/ 父证据。指出需求级缺项、草案未知模型400与G0 404冲突、官方S1未合入边界。不编辑、不测试、不读密钥、不写文件。最终返回简洁交接：结论、缺项/风险、证据路径、未验证范围。","status":"in_progress","blockedBy":[],"writeScopes":[],"ready":false,"writeScopeWarnings":[],"owner":"requirements"}
```

## 工具调用 · `glob`

调用 ID：`call_00_bg8xzQt9GnbwIcAF5Tqz1558`

```text
{
  "pattern": "records/sprint-3/B3/20261219-sprint3/**/*"
}
```

## 工具调用 · `read`

调用 ID：`call_01_uMgs6TB8vn3x5FjkXW3C8072`

```text
{
  "file_path": "docs/sprint-3-simulation.md"
}
```

## 工具调用 · `read`

调用 ID：`call_02_SEl6EvdFkFI5rsRbEs3e1396`

```text
{
  "file_path": "docs/simulation-contract-v2.md"
}
```

### 实际结果 · `glob` · `call_00_bg8xzQt9GnbwIcAF5Tqz1558`

```text
records/sprint-3/B3/20261219-sprint3/red-compile.txt
records/sprint-3/B3/20261219-sprint3/red-compile2.txt
records/sprint-3/B3/20261219-sprint3/red.txt
records/sprint-3/B3/20261219-sprint3/reference_service.py
records/sprint-3/B3/20261219-sprint3/verify_sprint3.py
records/sprint-3/B3/20261219-sprint3/__pycache__/reference_service.cpython-315.pyc
records/sprint-3/B3/20261219-sprint3/__pycache__/verify_sprint3.cpython-315.pyc
records/sprint-3/B3/20261219-sprint3/__pycache__/reference_service.cpython-313.pyc
records/sprint-3/B3/20261219-sprint3/http-evidence.json
records/sprint-3/B3/20261219-sprint3/http-verification.txt
records/sprint-3/B3/20261219-sprint3/VerifySprint3Constraints.java
records/sprint-3/B3/20261219-sprint3/database-constraints.txt
records/sprint-3/B3/20261219-sprint3/upgrade-before.txt
records/sprint-3/B3/20261219-sprint3/fresh-schema.txt
records/sprint-3/B3/20261219-sprint3/upgraded-schema.txt
records/sprint-3/B3/20261219-sprint3/stored-history.txt
records/sprint-3/B3/20261219-sprint3/core-application-build.txt
records/sprint-3/B3/20261219-sprint3/upgrade-migration.txt
records/sprint-3/B3/20261219-sprint3/upgrade-retry.txt
records/sprint-3/B3/20261219-sprint3/module-tests.txt
records/sprint-3/B3/20261219-sprint3/registered-java-suite.txt
records/sprint-3/B3/20261219-sprint3/README.md
```

### 实际结果 · `read` · `call_01_uMgs6TB8vn3x5FjkXW3C8072`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/docs/sprint-3-simulation.md</path>
<type>file</type>
<content>
1: # Sprint 3 · 多算例稳态潮流仿真（4.4.4 提案）
2: 
3: 老师要求在 SConnect 的仿真工程师角色下集成开源仿真软件。以下模型、参数和排期由小组提出。当前范围为平衡三相交流稳态潮流，不含自由绘图、电磁暂态或通用电路编辑。组长在答辩前确认课程对电路仿真覆盖面的要求。
4: 
5: ## 演示与验收
6: 
7: 仿真工程师先运行原双节点算例，再切换到三节点。保持 A 不变，把 B 的有功从 1 MW 改到 1.5 MW，重新运行，观察两段线路的负载率和末端电压。再单独改变 B 的无功，打开历史详情核对两次输入和结果。切换模型后清空旧结果，避免把旧电压标在新节点上。
8: 
9: |必做需求|独立验收|
10: |---|---|
11: |R11 多算例与独立调参|T11 保留双节点默认和倍率行为。三节点覆盖默认、仅改 P、仅改 Q、两处同时改变、边界及越界。按 ID 与独立计算对照，检查 A、B 未互换。|
12: |R12 拓扑与历史|T12 真实页面按连接关系显示节点电压和线路负载率。刷新后从本人历史还原模型、输入和结果。验证旧历史、同租户其他用户、跨租户、超时、失败后重试及换号。|
13: 
14: 选做项按顺序为越限文字与颜色提示、同一模型多次成功结果的曲线对比。若实现提示，按未舍入值判断线路超过 100% 或电压超出 [0.95, 1.05] p.u.，仅作课堂演示。阈值边界用受控数据验证，单列真实运行结果。
15: 
16: ## 接口草案
17: 
18: 沿用 [G0 v2](simulation-contract-v2.md) 的路由、权限、错误处理、分页、精度与双节点契约。下列扩展由同学 1、2、3 联合确认后实施。前端选中三节点时预填以下默认值并完整提交，Core 校验后转发到 /simulate。
19: 
20: ~~~json
21: {"caseId":"three-bus-20kv-v1","loads":[{"busId":"BUS-A","pMw":1,"qMvar":0.3},{"busId":"BUS-B","pMw":1,"qMvar":0.3}]}
22: ~~~
23: 
24: - 20 kV 电源 BUS-SLACK（1 p.u.、0°）经 LINE-1 到 BUS-A，再经 LINE-2 到 BUS-B。两段各 1 km，每公里 R 为 0.2 Ω、X 为 0.4 Ω，并联电容与电导为零，额定电流各 0.1 kA。A、B 各接一处恒功率负荷。
25: - 每个负荷的 pMw 取 [0, 2]，qMvar 取 [0, 0.6]，只收有限 JSON 数字。A、B 各出现一次，顺序不限。未知字段、缺项、重复、未知模型及混用 loadFactor 和 loads 均返回 400，不写历史。双节点仍只接受原字段。
26: - 成功结果沿用 buses 和 lines，三节点必须恰有上述三个节点、两条线路，按 ID 映射到固定拓扑。Core 拒绝缺失、重复、未知或非有限的结果。显示电压 6 位小数、负载率 4 位，保留数值表。
27: - Core 以 caseId 区分输入。三节点受理后保存 loads 快照，详情返回该快照，列表显示模型和状态，省略不适用的 loadFactor。旧记录仍读原倍率。失败详情保留输入和安全错误码。禁止用当前表单重建历史。验证空库建表及原库升级，核查旧记录数量和归属。
28: 
29: ## 分工与冻结时间
30: 
31: |时间|负责人及产物|
32: |---|---|
33: |12/20|组长核对 4.4.3 验收状态，协调接口确认。同学 1 提供模型和数值样例，2 提供请求、响应与迁移方案，3 提供拓扑映射，4 独立准备预期值，5 固定测试环境。|
34: |12/21|1 实现求解与模块测试，2 完成校验、历史和权限回归，3 完成参数表单、拓扑和详情。三人提交真实联调证据后冻结功能，未完成项登记阻塞。|
35: |12/22～23|4 在同一候选执行 T11、T12、T09、T10、原版及最终全量回归和测试工程师对照实验。5 复验升级、干净部署、性能、安全及恢复，3 彩排，组长核对三轮度量和交付索引。|
36: 
37: 同学 4 用独立的径向网络前推回代法或可复算的独立参考值核对默认和扰动结果，记录输入、单位、收敛条件及误差。零负荷应得到全网 1 p.u. 和零线路电流。B 为零且 A 采用原负荷时，第一段应复现双节点结果，第二段电流为零。沿用 v2 对应指标容差，联验前确认。
38: 
39: 各任务按 [测试规范](testing.md) 保留先失败、实现、复测及四角色记录。报告按版本列出通过、失败、阻塞、未执行及缺陷复测，保留命令、提交、镜像和原始输出。开发自测与独立验收分开统计。若进度不足，先取消选做项，保留完整回归和未通过项。

(End of file - total 39 lines)
</content>
```

### 实际结果 · `read` · `call_02_SEl6EvdFkFI5rsRbEs3e1396`

````text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/docs/simulation-contract-v2.md</path>
<type>file</type>
<content>
1: # Sprint 2 仿真接口契约 · G0 v2
2: 
3: 2026-12-18 · 4.4.3 组内联调基线 · R09/T09、R10/T10
4: 
5: 以 [4.4.2 RC](https://github.com/k0mondor/SE-Testing-Lab/commit/c049f1f) 为回归基线，对照 [#18 的求解服务](https://github.com/k0mondor/SE-Testing-Lab/pull/18)（2ead691）和 [#27 的 Core](https://github.com/k0mondor/SE-Testing-Lab/pull/27)（c4a2b3e，增量核对至 8f13a3b）。本文定义第二阶段的目标行为，分支提交与整版验收分别记录。第一轮仍按 [G0 v1](architecture.md) 拒绝倍率字段，不追溯生成历史。
6: 
7: ## 1. 接口和身份
8: 
9: |调用者|方法与路径|成功返回|
10: |---|---|---|
11: |控制台 → Core|POST /api/simulation/run|200，本次完整结果|
12: |控制台 → Core|GET /api/simulation/history?page=0&pageSize=20|200，本人的摘要页|
13: |控制台 → Core|GET /api/simulation/history/{runId}|200，本人的单条详情|
14: |Core → 内网|POST http://simulation:8080/simulate|200，求解结果|
15: 
16: 三个公开接口均通过现有认证客户端调用。匿名或登录失效 401，系统管理员、租户管理员、普通用户 403。仅当前租户的 SIMULATION_ENGINEER 可运行及读取本人历史。建号权限沿用 R01。列表、计数、详情都必须同时限制 tenantId 和 userId，值仅取自登录上下文。前端隐藏菜单不能代替服务端检查。
17: 
18: ## 2. 运行与倍率
19: 
20: Content-Type 为 application/json，正文最多 4096 个 UTF-8 字节。只接受单个对象，拒绝重复键、尾随内容和额外字段，包括 userId、tenantId、runId、endpoint。以下两个请求均合法。
21: 
22: ```json
23: {"caseId":"two-bus-20kv-v1"}
24: ```
25: 
26: ```json
27: {"caseId":"two-bus-20kv-v1","loadFactor":1.25}
28: ```
29: 
30: - caseId 必填，非字符串、空或全空白返回 400。其他非空字符串按原值精确匹配，不自动去空格，未知值返回 404。
31: - loadFactor 省略时为 1.0。显式值为有限 JSON 数字，闭区间 [0.5, 1.5]。拒绝 null、字符串、布尔、非有限和越界值。未约定步长或小数位限制，前端不截断、不静默夹到边界。用户清空输入时应明确提示或显式恢复默认值。
32: - 求解端按 P = 1.0 × loadFactor MW、Q = 0.3 × loadFactor Mvar 同步缩放。拓扑、基准电压和线路参数不变。每次独立建模，禁止直接将上次输出乘倍率。
33: - Core 仅转发 caseId 和显式提供的 loadFactor。省略时保持第一轮内部请求。内部成功体严格只有 caseId、converged、buses、lines。Core 校验后补入本次 UUID runId 和生效 loadFactor。不要在内部成功体增加这两个字段。
34: 
35: ### 公开成功响应示例
36: 
37: 以下为契约示例，编号及时间仅用于说明关联关系。示例数值按独立参考计算。
38: 
39: ```json
40: {
41:   "runId":"875273ae-d5c2-45b2-8d09-a69fab2749c6",
42:   "caseId":"two-bus-20kv-v1",
43:   "loadFactor":1.25,
44:   "converged":true,
45:   "buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-LOAD","voltagePu":0.9989984318420351}],
46:   "lines":[{"id":"LINE-1","loadingPercent":37.71098120136258}]
47: }
48: ```
49: 
50: 对象按 ID 匹配，数量固定，不得缺失、重复或出现非有限值。电压展示 6 位小数，线路负载率展示 4 位，loadingPercent 已经是百分数。计算偏差用原值，历史保留原精度。
51: 
52: ## 3. 受理、错误与落库
53: 
54: 通过鉴权及全部入口校验后才受理。调用下游前生成 runId 和 UTC 受理时间。每次受理独立编号，无幂等去重。单次下游连接上限 2 秒，总时限 5 秒覆盖完整正文，页面等待上限 10 秒，均不自动重试。页面等待超时不能推断服务端已取消或未写入。先刷新历史，再由用户决定是否重试。
55: 
56: |情形|HTTP 与标识|历史|
57: |---|---|---|
58: |未登录、无权限|401、403，平台认证错误|不写|
59: |入口格式或倍率错误、未知算例|400 INVALID_INPUT、404 UNKNOWN_CASE|不写|
60: |入口超限、媒体错误|413 PAYLOAD_TOO_LARGE、415 UNSUPPORTED_MEDIA_TYPE|不写|
61: |成功|200|SUCCESS，写完整公开结果|
62: |受理后下游返回匹配的受控错误|400 INVALID_INPUT、404 UNKNOWN_CASE、413 PAYLOAD_TOO_LARGE、415 UNSUPPORTED_MEDIA_TYPE、422 NOT_CONVERGED|写失败状态|
63: |下游 500、无效成功体、未知状态或不匹配的错误码|502 SIMULATION_BAD_RESPONSE|写失败状态|
64: |连接被拒、服务明确不可用或下游 503|503 SIMULATION_UNAVAILABLE|写失败状态|
65: |连接或完整请求超时|504 SIMULATION_TIMEOUT|写失败状态|
66: |持久化失败|500 GENERAL，平台安全消息|不返回成功，不再次求解，不承诺补写，按数据库实况核查|
67: 
68: 业务错误示例
69: 
70: ```json
71: {"error":{"code":"NOT_CONVERGED","message":"仿真未收敛"}}
72: ```
73: 
74: 失败状态与 errorCode 相同，不含结果、下游原文、SQL、地址、令牌或堆栈。成功结果 JSON 上限 8192 个 UTF-8 字节。受理后同步保存再响应。禁止仅凭 HTTP 状态判断是否落库。真实停容器可能引发连接超时，按 [#30](https://github.com/k0mondor/SE-Testing-Lab/issues/30) 保留观测与判据差异，另测明确拒绝及慢正文。
75: 
76: ## 4. 历史列表与详情
77: 
78: page 默认 0、从 0 开始，pageSize 默认 20、范围 1–100，均为整数。负页码或非法页长为 400 INVALID_INPUT。无法绑定为整数的请求按 400 处理，页面兼容平台错误体，联调需验证。按 createdAt 降序、runId 降序排列。时间存 UTC 毫秒，接口为 ISO 8601 UTC 字符串，页面标明显示时区。稳定翻页测试使用固定数据集，期间新增记录时从首页刷新。
79: 
80: ```json
81: {
82:   "data":[
83:     {"runId":"37e29265-b32d-4039-9004-a95953190398","caseId":"two-bus-20kv-v1","loadFactor":1.2,"createdAt":"2026-12-18T08:01:11.226Z","status":"SIMULATION_UNAVAILABLE","errorCode":"SIMULATION_UNAVAILABLE"},
84:     {"runId":"875273ae-d5c2-45b2-8d09-a69fab2749c6","caseId":"two-bus-20kv-v1","loadFactor":1.25,"createdAt":"2026-12-18T08:00:00Z","status":"SUCCESS"}
85:   ],
86:   "totalElements":2,"totalPages":1,"hasNext":false
87: }
88: ```
89: 
90: - 列表不含 result。无记录时 data 为空数组、两项计数为 0、hasNext 为 false。超末页同样为空，保留真实总数和页数。查询不触发求解，不新增记录。
91: - 成功详情为成功摘要加 result 对象，内容与第 2 节当次响应等价，外层和内层 runId 一致，省略 errorCode。失败详情与失败摘要相同，省略 result。两种响应均不返回归属字段。
92: - 详情路径使用标准 8-4-4-4-12 十六进制 UUID，大小写均可。格式错误 400 INVALID_INPUT。不存在、同租户他人、其他租户均为 404 HISTORY_NOT_FOUND，统一提示“历史记录不存在”。存储结果无法解析为 500 HISTORY_RESULT_INVALID。
93: - 页面提交立即清旧表并禁重复提交。失败后恢复按钮，不展示上次结果。账号切换时清空查询缓存、详情和运行结果，取消或忽略迟到响应。详情显示当次倍率，禁止用当前输入替代。当前不提供删除、搜索、导出或管理员代查。
94: 
95: ## 5. 联验与合并条件
96: 
97: |入口|执行与通过条件|负责人|
98: |---|---|---|
99: |T09 / Y|省略、1.0 计算等价，0.5、1.25、1.5 对照下表。低高低及并发调用逐次校验，拒绝非法值|1 提供基准，4 独立复核|
100: |T09 / INT|验证 4096/4097 字节、重复键、null、布尔、0.49999、1.50001。入口拒绝下游调用和历史增量均为 0。受理后注入 422、502、503、504，各保存一条失败记录|2、4|
101: |T10 / INT|A、B 同租户，C 异租户。A 的成功与失败详情仅 A 可读。B、C 取同一 ID 与不存在 ID 响应等价。比较三人列表总数。验证空页、越界页、同毫秒排序、重启持久化|2、4、5|
102: |页面 / INT|正常运行、倍率提示、双击、超时恢复、历史空态、翻页、详情和账号切换。浏览器与直接 API 分开留证|3、4|
103: |升级 / X|空库安装与首轮旧库保卷升级分别验证，复核原角色、原数据及固定算例；求解服务停止时仍可读取已有历史|5、2、4|
104: 
105: |倍率|BUS-LOAD（p.u.）|LINE-1（%）|
106: |---|---:|---:|
107: |0.5|0.9995997494508316|15.075318337797864|
108: |1.0|0.9991989968543008|30.16272930776694|
109: |1.25|0.9989984318420351|37.71098120136258|
110: |1.5|0.9987977407815526|45.262270281756926|
111: 
112: BUS-SLACK 恒为 1.0。按 #18 reference.py 的两节点高电压根公式复算，电压绝对容差 1e-8 p.u.，线路负载率绝对容差 1e-5 个百分点。数值表为预期，不能替代实际执行记录。
113: 
114: 先同步 #18 与 main，再用 #27 和前端统一候选复核。截至 #27 的 8f13a3b，生成的 paths.ts 仅登记了仿真运行接口，两个历史路由仍待补齐。同学2提供 OpenAPI，同学3更新生成客户端，合入前在 app 目录执行 python -B -m unittest discover -s script/test -p test_api_contract.py -v，确认两个路由有声明，不放宽断言。4.4.3 是课程版本，#27 中 4.4.2-SNAPSHOT 和 4.4.2.0 分别是 Maven 版本和迁移编号。保留原版本映射与升级日志。
115: 
116: 各成员在原任务归档 SHA、数据初态、独立预期、实际响应与复测，严禁提交凭据。测试工程师按[改进方案](dsh-practice.md)单列漏判、误报和阻塞。组长核对统一版本后签核。

(End of file - total 116 lines)
</content>
````

## 工具调用 · `bash`

调用 ID：`call_00_Tdosiatl8Yue9IqQZLRo1347`

```text
{
  "description": "List evidence directory and check README",
  "command": "ls -la records/sprint-3/B3/20261219-sprint3/ | head -40; echo ---; file records/sprint-3/B3/20261219-sprint3/README.md; wc -l records/sprint-3/B3/20261219-sprint3/README.md"
}
```

### 实际结果 · `bash` · `call_00_Tdosiatl8Yue9IqQZLRo1347`

```text
total 744
drwxr-xr-x@ 23 chellyma  staff    736 Dec 19 15:34 .
drwxr-xr-x@  3 chellyma  staff     96 Dec 19 15:15 ..
-rw-r--r--@  1 chellyma  staff  10511 Dec 19 15:34 README.md
-rw-r--r--@  1 chellyma  staff   3904 Dec 19 15:31 VerifySprint3Constraints.java
drwxr-xr-x@  5 chellyma  staff    160 Dec 19 15:29 __pycache__
-rw-r--r--@  1 chellyma  staff  44582 Dec 19 15:32 core-application-build.txt
-rw-r--r--@  1 chellyma  staff    482 Dec 19 15:31 database-constraints.txt
drwxr-xr-x@  3 chellyma  staff     96 Dec 19 15:34 dsh
-rw-r--r--@  1 chellyma  staff    498 Dec 19 15:32 fresh-schema.txt
-rw-r--r--@  1 chellyma  staff  15333 Dec 19 15:30 http-evidence.json
-rw-r--r--@  1 chellyma  staff   6638 Dec 19 15:30 http-verification.txt
-rw-r--r--@  1 chellyma  staff  59235 Dec 19 15:32 module-tests.txt
-rw-r--r--@  1 chellyma  staff  49932 Dec 19 15:15 red-compile.txt
-rw-r--r--@  1 chellyma  staff  49189 Dec 19 15:15 red-compile2.txt
-rw-r--r--@  1 chellyma  staff  63332 Dec 19 15:16 red.txt
-rw-r--r--@  1 chellyma  staff   4871 Dec 19 15:29 reference_service.py
-rw-r--r--@  1 chellyma  staff    693 Dec 19 15:33 registered-java-suite.txt
-rw-r--r--@  1 chellyma  staff   2125 Dec 19 15:32 stored-history.txt
-rw-r--r--@  1 chellyma  staff    281 Dec 19 15:32 upgrade-before.txt
-rw-r--r--@  1 chellyma  staff   1465 Dec 19 15:32 upgrade-migration.txt
-rw-r--r--@  1 chellyma  staff   1334 Dec 19 15:32 upgrade-retry.txt
-rw-r--r--@  1 chellyma  staff    826 Dec 19 15:32 upgraded-schema.txt
-rw-r--r--@  1 chellyma  staff  18103 Dec 19 15:29 verify_sprint3.py
---
records/sprint-3/B3/20261219-sprint3/README.md: Unicode text, UTF-8 text, with very long lines (373)
      69 records/sprint-3/B3/20261219-sprint3/README.md
```

## 工具调用 · `read`

调用 ID：`call_01_H68mEeT0OStdBrqXTyCQ1788`

```text
{
  "file_path": "docs/backend-sprint3.md"
}
```

## 工具调用 · `read`

调用 ID：`call_02_3b4pgD0xGfFeBQEQ7g8j4660`

```text
{
  "file_path": "docs/team-plan/03-backend.md"
}
```

### 实际结果 · `read` · `call_01_H68mEeT0OStdBrqXTyCQ1788`

````text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/docs/backend-sprint3.md</path>
<type>file</type>
<content>
1: # Sprint 3 后端：多算例校验、负荷快照与历史升级
2: 
3: 本文对应同学 2 的 B3 / Issue [#42](https://github.com/k0mondor/SE-Testing-Lab/issues/42)，在已合并的 Sprint 2 基线上实现 [Sprint 3 多算例提案](sprint-3-simulation.md) 的后端部分。官方同学 1 三节点求解实现尚未合入；控制器和数据库先用与提案一致的契约及真实 pandapower 临时参考服务验证，正式 S1 到位后仍需按最终返回联调。
4: 
5: ## 双模型请求
6: 
7: 仍使用原有路由、鉴权、4096 UTF-8 字节上限、2s 连接/5s总超时和错误体，只有当前租户 `SIMULATION_ENGINEER` 可调用。
8: 
9: | 算例 | 接受字段 | 约束 |
10: |---|---|---|
11: | `two-bus-20kv-v1` | `caseId`，可选 `loadFactor` | 与原第二轮完全相同；loadFactor 为有限 JSON 数字，默认1.0，闭区间[0.5,1.5]；出现 loads 或额外字段返回400 |
12: | `three-bus-20kv-v1` | 必填 `caseId`、`loads` | 不接受 loadFactor 或其他字段；混用、缺失、重复键均返回400 |
13: 
14: 三节点 loads 必须是恰有两个对象的数组。每个对象只能含 busId、pMw、qMvar；busId 只能是 BUS-A、BUS-B 且各出现一次，顺序不限。pMw 为有限 JSON 数字且属于 [0,2] MW，qMvar 为有限 JSON 数字且属于 [0,0.6] Mvar。布尔、字符串、null、对象/数组、NaN/Infinity、溢出和越界值在入口返回400，不调用下游、不写历史。
15: 
16: ```json
17: {"caseId":"three-bus-20kv-v1","loads":[
18:   {"busId":"BUS-A","pMw":1,"qMvar":0.3},
19:   {"busId":"BUS-B","pMw":1,"qMvar":0.3}
20: ]}
21: ```
22: 
23: core 只向下游转发规范 caseId 和对应字段：三节点只发送 caseId 与 loads，顺序与提交一致；双节点保持省略默认倍率时的旧内部请求。身份、令牌、租户、runId、endpoint 和任何伪造字段都不会转发。
24: 
25: > 契约待确认：组长提案写“未知模型…返回400”，G0 v2 及已合并回归要求普通未知 caseId 返回404 UNKNOWN_CASE。当前实现保留简单未知请求的404，同时把携带 loads 的未知模型或畸形多算例请求作为入口格式错误返回400。已在 Issue #42 标识，待组长确认后如调整只改入口映射，不影响历史与数据。
26: 
27: ## 公开结果与下游校验
28: 
29: 双节点响应字段保持不变：runId、caseId、loadFactor、converged、buses、lines。三节点响应为 runId、caseId、loads、converged、buses、lines，省略不适用的 loadFactor；loads 是规范化数值快照，保持提交顺序。
30: 
31: ```json
32: {
33:   "runId":"cff67bb3-9db6-4201-9f3e-d4f601eba997",
34:   "caseId":"three-bus-20kv-v1",
35:   "loads":[{"busId":"BUS-A","pMw":1.0,"qMvar":0.3},{"busId":"BUS-B","pMw":1.0,"qMvar":0.3}],
36:   "converged":true,
37:   "buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-A","voltagePu":0.998394606302},{"id":"BUS-B","voltagePu":0.997592311923}],
38:   "lines":[{"id":"LINE-1","loadingPercent":60.39833371},{"id":"LINE-2","loadingPercent":30.21130827}]
39: }
40: ```
41: 
42: 三节点下游 200 仍必须严格只含 caseId、converged、buses、lines；caseId 必须匹配请求。buses 恰为 BUS-SLACK、BUS-A、BUS-B，lines 恰为 LINE-1、LINE-2，每个 ID 唯一且数值有限。缺失、重复、未知 ID、非有限值、额外诊断、converged=false 或错误模型均映射为502 SIMULATION_BAD_RESPONSE，不返回部分成功数据。既有下游状态、业务错误码、503/504 和脱敏规则保持 G0 v2。
43: 
44: ## 历史快照与查询
45: 
46: 三节点请求一旦通过入口校验即视为受理：在其后真实求解成功、受控失败、服务停止或超时，都会保存提交时的 loads 规范化快照和安全结果/错误码。拒绝请求不写历史。双节点继续保存生效 loadFactor；三节点 loadFactor为空、loads_json非空，两种输入在服务层与数据库层互斥。
47: 
48: 列表仍为 `GET /api/simulation/history?page=0&pageSize=20`，详情 `GET /api/simulation/history/{runId}`，按 createdAt DESC、runId DESC 稳定分页，UTC 毫秒输出 ISO-8601 Z。仅本人可读，跨用户、跨租户与不存在详情统一404。
49: 
50: - 旧/双节点列表项：runId、caseId、loadFactor、createdAt、status，失败项附 errorCode；详情成功附 result，失败无 result。仍省略不适用的 loads。
51: - 三节点列表项：runId、caseId、loads、createdAt、status，失败项附 errorCode；不返回 loadFactor 或 result。
52: - 三节点成功详情：同一摘要加 result，result 与当次公开响应等价；失败详情保留 loads 和 errorCode，无 result。
53: - 快照来自写入时请求并被持久化，查询不读取当前页面或当前表单。数值按 IEEE 双精度规范序列化，因此 JSON 的 1 与 1.0 都表示同一数值；顺序保留提交顺序。结果 JSON 仍限制8192 UTF-8字节，loads快照数据库列512字符且服务检查512 UTF-8字节。
54: 
55: ## 数据模型与正式迁移
56: 
57: 已合并的4.4.2表保留在原迁移4.4.2.0中不改。新代码与依赖版本升至4.4.3-SNAPSHOT，包内规范化版本4.4.3.0；仓库core、connectivity、edgeruntime共81个POM同步，未增加外部依赖。
58: 
59: 新迁移 `V4_4_3_0Migration` / `upgrade/lts/4.4.3.0/schema_update.sql`：
60: 
61: 1. 添加可空 loads_json VARCHAR(512)。
62: 2. 将 load_factor 改为可空，保留已有旧值。
63: 3. 移除无条件 load_factor 范围约束，添加 simulation_history_case_input_check：双节点必须load_factor非空且在[0.5,1.5]且loads_json空；三节点必须load_factor空、loads_json非空且 octet_length<=512。
64: 4. 保留结果/错误形态约束、主键、UTC列及两个归属索引。
65: 
66: 空库 schema-entities.sql 直接声明最终形状。升级由既有 SystemPatchApplier 在启动时选择(4.4.2.0,4.4.3.0]，成功后记录4.4.3.0，无需清库或手工SQL；强制重放已验证幂等。原始4.4.1.0/4.4.2.0迁移槽未改写。
67: 
68: ## 验证与限制
69: 
70: - 后端模块测试覆盖双节点兼容、三节点默认/边界/乱序、类型/范围/混用/重复键/额外字段、无效下游形状、成功与失败快照、旧记录和分页隔离。对应记录见 [Sprint 3 验收记录](../records/sprint-3/B3/20261219-sprint3/README.md)。
71: - 真实 PostgreSQL16.16验证：空库安装得到最终约束与索引；由已合并main的4.4.2安装器创建的真实旧库自动升到4.4.3.0，两条旧记录(成功/失败)归属、输入、结果字节和状态完整保留；强制重放后仍完整。
72: - 官方同学1三节点服务未合入，真实HTTP的当前下游是本人使用仓库锁定pandapower3.5.6运行的临时参考服务，只用于验证core接口、持久化与网络路径。它不属于同学1交付物，不能记为S1完成或同学4独立数值验收；官方服务到位后需复核内部响应字段、边界和故障映射。
73: - 正式Docker/Windows部署、页面拓扑与人工演示、性能/高可用/安全测试由同学3/4/5及组长继续。后端不实现自由绘图、电磁暂态或通用电路编辑。

(End of file - total 73 lines)
</content>
````

### 实际结果 · `read` · `call_02_3b4pgD0xGfFeBQEQ7g8j4660`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/docs/team-plan/03-backend.md</path>
<type>file</type>
<content>
1: # 同学2任务书：角色权限、核心接口与历史记录
2: 
3: 第三轮按[多算例仿真提案](../sprint-3-simulation.md)落实 R11/T11、R12/T12，保留以下回归与交付任务。
4: 
5: ## 怎样证明平台控制了仿真请求（INT）
6: 
7: 在 [#8](https://github.com/k0mondor/SE-Testing-Lab/issues/8) 交付一组脱敏请求与结果，供同学4复验。按 [G0](../architecture.md) 核对真实平台和模拟下游，分别标明环境。
8: 
9: |阶段|操作与通过条件|
10: |---|---|
11: |第一轮 · 身份|租户管理员建工程师并真实登录。对同一合法输入分别用未登录、普通用户、管理员和工程师调用。前三者依次为 401、403、403，拒绝前后下游计数不增加。工程师可完成真实求解。|
12: |第一轮 · 边界|对照浏览器 POST /api/simulation/run、core 的 runId 和内网 POST /simulate。首轮只转发 caseId，不传身份、令牌、租户或 runId。检查空白 ID、额外字段、无效成功体及慢响应正文。超时应覆盖读取正文，失败不返回成功数据。|
13: |第二轮|先写倍率与历史的预期，再实现和复测。用同租户两人、另一租户一人核对列表总数及详情。不可见与不存在记录均返回 404，拒绝请求不写历史。构造相同时间记录，核对稳定翻页。|
14: |第三轮|在最终数据库迁移后复验原账号权限、历史可见性和旧缺陷。与同学5核对升级前后数据。|
15: 
16: **交接** 给同学3错误码和页面状态对照，给同学4可复跑命令、调用计数或隔离日志及测试 SHA。用请求时间和受控输入关联下游，不为取证改变转发契约。
17: 
18: ## 1. 职责与交付成果
19: 
20: 负责在SConnect core中实现仿真工程师角色、服务端权限检查、仿真调用接口、租户隔离及历史持久化。所有用户请求经core认证、校验和处理。
21: 
22: 提交成果包括角色及权限实现、接口代码、数据库迁移、模块测试、账号配置说明、接口说明、配置项和运行记录。
23: 
24: ## 2. 开发范围与现有条件
25: 
26: 主要维护app/deliverable/core/内相关controller、service、DAO、权限逻辑及迁移文件，遵循现有工程约定。
27: 
28: 角色调查入口为src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java。实际实现需覆盖用户保存、身份令牌、权限检查及前端权限信息，不限于枚举修改。
29: 
30: 计算由同学1负责，页面由同学3负责，根部署由同学5负责。生成API客户端或契约文件前，应确认现有生成流程和唯一维护人，避免手工修改后被生成流程覆盖。
31: 
32: ## 3. 启动任务：12月10日
33: 
34: 1. 调查现有角色、用户、令牌、租户上下文和权限拦截，提交涉及文件及变更方案。
35: 2. 提交仿真工程师角色的创建、分配、登录及权限方案，由组长确认。
36: 3. 提交core接口草案，与同学1、3、4核对请求、结果、状态和权限矩阵。
37: 4. 使用模拟下游服务建立客户端及权限模块测试，支持与仿真服务并行开发。
38: 
39: 角色方案须在真实账号和服务端生效。仅隐藏菜单或使用系统管理员账号不满足新增角色要求。角色链变更范围超出预期时，应及时提交影响分析。
40: 
41: ## 4. Sprint任务安排
42: 
43: |阶段|实施内容|提交成果|截止节点|
44: |---|---|---|---|
45: |Sprint 1|角色分配与登录、运行接口、内部客户端、参数及异常处理|角色和接口实现、模块测试、账号操作说明|12/12真实调用；12/14阶段提交|
46: |Sprint 2|参数扩展、历史迁移、列表与详情、租户隔离|历史模型及接口、迁移、隔离测试|12/17集成；12/19阶段提交|
47: |Sprint 3|权限兼容、迁移复验、安全及回归缺陷修复|最终后端、配置与迁移说明、测试结果|12/23完成|
48: 
49: ### 4.1 Sprint 1实施要求
50: 
51: - 支持创建或分配仿真工程师角色，并验证实际登录与运行权限。
52: - 在服务端校验身份、权限、租户和参数；用户及租户信息取自认证上下文。
53: - 通过内部客户端调用真实仿真服务，设置明确超时。
54: - 映射计算失败、服务异常和超时，不将失败转换为业务成功。
55: - 限制面向用户的错误信息，不泄露内部地址凭证或异常栈。
56: - 完成正常角色、无效身份、无权限、非法参数和下游故障测试。
57: 
58: ### 4.2 Sprint 2实施要求
59: 
60: - 接入倍率和结果对照，保证core与仿真服务的边界一致。
61: - 设计历史记录字段：运行标识、所属租户及用户、算例、输入、时间、状态、结果或错误摘要。
62: - 明确失败记录保存规则、数据大小限制、重复提交行为及时间口径。
63: - 使用工程既有迁移机制创建表和索引，提供分页列表及详情。
64: - 列表和详情均校验归属；拒绝跨租户ID访问和请求字段伪造。
65: - 验证普通账号访问、历史排序、分页、失败状态及迁移结果。
66: 
67: ### 4.3 Sprint 3实施要求
68: 
69: - 修复功能、安全和故障测试发现的问题，验证上一轮数据升级。
70: - 回归既有管理员登录及受角色变更影响的用户流程。
71: - 配合同学5完成空环境及升级环境复现，提交配置、错误定义和限制说明。
72: 
73: ## 5. 接口与权限材料
74: 
75: core接口说明须包含路径、方法、输入、输出、状态及错误码、权限、分页、请求限制和超时。第一轮提交正常及拒绝样例，第二轮补充历史列表和详情。
76: 
77: 权限矩阵须明确角色分配者、运行者及历史查询者。管理员是否具有运行权限或跨用户查询权限须单独确认。前端显示和服务端鉴权使用一致定义。
78: 
79: 账号和租户测试须使用真实身份令牌；仅模拟role字符串不足以证明完整权限链有效。令牌和密码不得进入公开记录。
80: 
81: ## 6. PR安排与依赖
82: 
83: |PR代号|提交内容|前置条件|并行安排|
84: |---|---|---|---|
85: |B1-a|角色、权限链及测试|组长确认角色方案及G0权限矩阵|可与服务、页面及原版测试并行|
86: |B1-b|运行接口、内部客户端、参数及异常处理|G0；真实验收需S1服务|模块测试可先使用模拟下游|
87: |B2-a|历史迁移、DAO、service及模块测试|第二轮历史定义|页面按共同定义开发|
88: |B2-b|参数、历史接口及隔离测试|B2-a及真实参数服务|同学4提前编写系统用例|
89: |B3|校验双模型请求、保存负荷快照并验证升级、缺陷修复、兼容测试及最终说明|接口确认后开发，接入真实求解器后联验|按问题分别提交|
90: 
91: 紧密关联且能够共同测试的改动可合并提交。前置PR未合并时须注明分支关系。全部PR由组长审核。
92: 
93: ## 7. 验证要求
94: 
95: 本成员负责模块测试，同学4负责独立系统验证，同学5负责非功能安全报告。允许引用相同证据，但须保持用例、版本和结论一致。
96: 
97: 最低验证范围：
98: 
99: 1. 仿真工程师可登录并运行，无效令牌及未登录请求被拒绝。
100: 2. 普通账号直接调用运行及历史接口被拒绝。
101: 3. 正常与边界参数处理一致，下游故障和超时返回约定错误。
102: 4. 两个租户分别生成数据，列表、详情及伪造字段均不能导致跨租户访问。
103: 5. 历史输入、时间、状态和结果对应，排序与分页符合定义。
104: 6. 既有登录及相关用户流程可用，迁移在空环境和上一轮环境验证。
105: 
106: PR写明实际模块测试命令、环境和结果。deploy/environment.ps1 build默认跳过测试，构建成功不得计为测试通过。运行中的core来自Linux卷，宿主源码变更后按deploy指南执行stop、sync、build、up，再进行系统验证。
107: 
108: ## 8. 提交与协作要求
109: 
110: 向同学3提供接口和账号角色准备步骤；向同学4提供权限矩阵、测试数据准备与迁移状态；向同学5提供配置键、内部网络要求及迁移步骤。组长接收阶段结论、PR和证据链接。
111: 
112: 验收条件：
113: 
114: - 角色在真实身份链及服务端生效，既有角色保持兼容。
115: - core实际调用仿真服务，无前端访问内部服务的旁路。
116: - 参数、异常、权限和租户隔离测试完成。
117: - 数据库变更可通过正式迁移复现，无遗漏手工SQL。
118: - 配置、接口和操作说明完整，原始记录与实际提交一致。
119: - 无未经协调的锁文件或生成文件变更，无凭证泄露及原始资料修改。

(End of file - total 119 lines)
</content>
```

## 工具调用 · `read`

调用 ID：`call_00_5QCHMKrsGm5Y3JNx3BFQ0760`

```text
{
  "file_path": "records/sprint-3/B3/20261219-sprint3/README.md"
}
```

## 工具调用 · `glob`

调用 ID：`call_01_p438fANaZHV6FVtzHVxM5843`

```text
{
  "pattern": "**/Simulation{Load,HistoryRecord,Controller,HistoryController,HistoryService}.java"
}
```

## 工具调用 · `glob`

调用 ID：`call_02_h1J4yNooDztOYStWHKB56179`

```text
{
  "pattern": "**/{JdbcSimulationHistoryDao,V4_4_3_0Migration}.java"
}
```

### 实际结果 · `read` · `call_00_5QCHMKrsGm5Y3JNx3BFQ0760`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/records/sprint-3/B3/20261219-sprint3/README.md</path>
<type>file</type>
<content>
1: # Sprint 3 后端：多算例校验、负荷快照与 4.4.3 升级
2: 
3: 执行日期：2026-12-19。基线为最新 main 2e1db8d（含已合并 PR #27、G0 v2 与 Sprint 3 提案）。任务 Issue [#42](https://github.com/k0mondor/SE-Testing-Lab/issues/42)，分支 feat/42-sprint3-multicase。范围是同学2的 B3 后端。
4: 
5: ## 结论
6: 
7: 后端候选实现保留双节点默认/倍率契约，新增三节点双负荷校验、严格结果验证、提交时负荷快照、成功/失败持久化、历史摘要/详情还原和正式4.4.3.0迁移。父模块回归56/56通过；真实PostgreSQL空库/升级/强制重放通过；真实core HTTP与真实pandapower临时参考服务183条检查通过。
8: 
9: 官方同学1三节点服务尚未合入。本目录的 reference_service.py 是同学2用仓库锁定 pandapower 3.5.6 运行的临时联调参考，用来验证 core→真实求解器→历史链路；不能记为同学1交付或同学4独立数值验收。正式S1到位后仍需按其实际响应复验。
10: 
11: ## 有效红灯与实现
12: 
13: - red-compile.txt、red-compile2.txt 保留新增测试自身漏声明异常/字符串拼接的编译修正；不把它们计作功能红灯。
14: - red.txt 是修正测试后的有效功能红灯：新增6项中5项因目标功能未实现失败（三节点有效请求被400拒绝、错误下游形状未到502、失败快照/缺项语义未实现），旧双节点兼容用例已通过。红灯日志只来自未实现三节点时的原main代码。
15: - SimulationController 以caseId区分模型，严格解析双节点/two或三节点/three。三节点只接受caseId与loads；loads恰两个，BUS-A/BUS-B各一次、顺序不限；每项仅busId/pMw/qMvar；p∈[0,2] MW、q∈[0,0.6] Mvar，有限JSON数字。拒绝布尔、字符串、null、非有限/溢出、重复/缺失/未知ID、额外字段、重复键、尾随、混用loadFactor与loads及错误两节点字段，均400且无下游调用/无历史。
16: - 三节点内部正文只含caseId和规范化loads，保留提交顺序；数值以双精度规范JSON输出(1与1.0数值等价)。双节点仍省略默认倍率的内部字段，显式倍率时才发送loadFactor。身份、租户、runId、endpoint不转发。
17: - 三节点下游成功体仍严格只有caseId/converged/buses/lines；buses恰BUS-SLACK/A/B，lines恰LINE-1/2，ID唯一且数值有限。缺失、重复、未知ID、非有限、额外字段、错误模型/converged均502且不返回部分结果。
18: - 双节点公开响应保持runId/caseId/loadFactor/converged/buses/lines。三节点公开响应为runId/caseId/loads/converged/buses/lines，省略loadFactor。失败仍固定安全错误。
19: - 受理后的三节点成功、下游失败、服务停止均保存loads_json快照；拒绝不写。旧双节点历史继续保存load_factor且loads_json为空。
20: - SimulationHistoryController列表/详情以原JSON结构兼容旧记录：双节点返回loadFactor且省略loads；三节点返回loads且省略loadFactor。列表无result；成功详情result与当次响应等价；失败保留快照和errorCode、无result。查询只读持久化快照，不用当前表单重建。归属仍仅认证工程师本人的tenantId+userId。
21: - 版本升到4.4.3-SNAPSHOT（规范化4.4.3.0），core/connectivity/edgeruntime共81个POM同步。新增V4_4_3_0Migration和upgrade/lts/4.4.3.0/schema_update.sql：load_factor可空、添加loads_json VARCHAR(512)、移除旧无条件倍率约束、添加双模型互斥与范围检查；4.4.1.0/4.4.2.0历史槽保留。
22: 
23: ## 模块测试
24: 
25: 最终命令：
26: 
27: ~~~~sh
28: GIT_CONFIG_COUNT=0 mvn -o -B -ntp -nsu \
29:   -f app/deliverable/core/src/application/pom.xml \
30:   -Dtest=ReportStoreContractTest,CustomerAssignmentRoutesTest,SimulationControllerTest,SimulationMulticaseControllerTest,SimulationHistoryControllerTest,SimulationHistoryServiceTest,SimulationHistorySchemaTest,SimulationClientTest,SimulationJwtTest,UserRoleAssignmentTest,SimulationEngineerValidatorTest,UnreadableRequestBodyHandlerTest,BaseControllerExceptionMappingTest \
31:   -Dsurefire.failIfNoSpecifiedTests=false test
32: ~~~~
33: 
34: module-tests.txt：**56/56通过**，0失败/错误/跳过，BUILD SUCCESS。计数：ReportStore5、CustomerAssignment7、SimulationController13、新增Multicase6、HistoryController4、HistoryService6、HistorySchema2、SimulationClient3、JWT1、RoleAssignment2、EngineerValidator3、UnreadableBody3、BaseController1。新增覆盖默认/上下界/乱序、双模型混用与所有非法类型、下游形状、成功/失败快照、旧历史结构、schema/迁移版本；原角色、安全400、超时与历史回归通过。
35: 
36: app/script/test/run.sh java已注册新增测试并全通过，见registered-java-suite.txt。core-application-build.txt记录4.4.3-SNAPSHOT boot JAR构建成功。
37: 
38: ## 真实 PostgreSQL 与迁移
39: 
40: 环境：隔离 PostgreSQL 16.16，JDK25，真实安装器和可启动core。数据库均为临时验收库，凭据未提交。
41: 
42: 1. **真实4.4.2旧库**：在隔离worktree用已合并main 2e1db8d的安装器初始化b2s3upgradecore/events。upgrade-before.txt记录schema_version=4004002000、历史列为run_id,tenant_id,user_id,case_id,load_factor,created_at,status,result_json,error_code（无loads_json），随后直接写入两条旧双节点历史：成功倍率1.25与失败NOT_CONVERGED倍率0.5，含已知租户/用户归属。
43: 2. **自动升级**：启动最终4.4.3 JAR连接旧库。upgrade-migration.txt记录发现10个迁移、Version increased 4.4.2.0→4.4.3.0、Applied schema/migration 4.4.3.0及patch完成。upgraded-schema.txt记录schema_version=4004003000、load_factor可空、loads_json存在、case_input/outcome/pkey约束、三索引（2归属+主键），两条旧记录的行数、归属、倍率、状态、错误码、结果字节265与原值完整保留。
44: 3. **空库**：用4.4.3安装器在全新b2s3freshcore/events安装成功。fresh-schema.txt记录同样版本4004003000、双模型列与约束、三索引。
45: 4. **幂等重放**：对已升级库设SKIP_PATCH_VERSION_CHECK=true再次启动新core，upgrade-retry.txt记录再次Apply 4.4.3.0成功；随后查询版本仍4004003000、行数仍2且内容不变。
46: 5. **数据库约束直测**：VerifySprint3Constraints.java与database-constraints.txt：两节点带loads、两节点缺倍率、倍率越界、三节点带倍率、三节点缺loads、未知case均SQLState23514拒绝；超长loads由VARCHAR(512)以22001拒绝；合法三节点(factor null+规范loads)接受并清理。
47: 
48: ## 真实 HTTP、快照、独立数值参考与隔离
49: 
50: verify_sprint3.py 通过真实工程师登录令牌驱动最终core；它自启临时 reference_service.py，使用真实pandapower 3.5.6 与 Flask/Waitress 服务。脚本还从 http-evidence.json 保存脱敏结果。真实HTTP共 **183条检查PASS**：
51: 
52: - 真实账号：engineer_a1/a2同租户、engineer_b1异租户全部密码登录，profile authority正确。
53: - 旧记录兼容：在最终空库schema预置一条旧双节点记录后，真实GET列表/详情返回loadFactor=1.25且无loads；双节点新请求倍率1.5仍返回旧6字段，详情result一致。
54: - 三节点场景：默认、仅提高B有功、仅改变B无功、B有功/无功同时改变、零负荷、逆序及上界；另租户B真实三节点运行。每次核对公开字段、提交顺序/数值快照、无loadFactor、详情result与当次响应等价、UTC时间在请求窗口内、列表只含安全摘要。
55: - 独立数值对照：脚本不调用pandapower计算参考，而用文档参数的径向网络前推回代固定点(复功率/线路阻抗)求电压与线路电流，再对照pandapower结果。最大电压绝对误差2.22e-16 p.u.，最大负载率误差4.65e-12个百分点，均小于1e-8 / 1e-5容差。零负荷得到全1.0 p.u.、两线路负载率0。此为主任务开发自测，不是同学1/4独立验收。
56: - 入口拒绝：缺loads、混用loadFactor+loads、两节点带loads、重复bus、P/Q超上界、布尔P、伪造tenant/user、带loads的未知模型、重复loads键均400且不增历史；普通未知case仍404 UNKNOWN_CASE，保留G0 v2。这是对草案“未知模型400”冲突的当前实现，已在Issue/文档登记待确认。
57: - 租户隔离：A2看到0条A1记录；B1只看到自己1条三节点成功，列表含loads且无loadFactor/result；A2/B1读A1详情均404 HISTORY_NOT_FOUND，A1读B1详情同404/同消息；伪造owner查询参数不扩大A1总数。
58: - 停服与恢复：停止临时pandapower服务后，A1的有效三节点请求返回503 SIMULATION_UNAVAILABLE，历史新增一条带提交时loads快照和安全errorCode、无result/loadFactor的失败；恢复服务后同请求成功并再留一条结果。最终A1共10条(旧预置1+双节点1+三节点成功6+失败1+恢复1)，加B1一条共11条。
59: - 持久化明细：stored-history.txt显示两节点行load_factor非空/loads_json NULL；三节点行load_factor NULL/loads_json为规范化快照；成功有result_json(约375–435字节)，失败result空/error_code=SIMULATION_UNAVAILABLE。最终按本人数据执行pageSize1/2/3/100与末页分页，顺序稳定。
60: 
61: ## 范围、边界与待确认
62: 
63: - **官方依赖**：同学1的三节点S1实现尚未出现/合并。临时参考服务只读提交自己的契约测试桩，不等于官方服务；接入官方服务后需按真实响应确认顺序/精度/错误并重跑真实联调。
64: - **接口草案冲突**：docs/sprint-3-simulation.md写未知模型400，G0 v2/旧回归写未知caseId404。当前保留普通未知404，把携带loads的未知/畸形多算例输入400，待组长裁定。若统一改400，只需调整入口映射及回归，不影响存储。
65: - **数值判定独立于核心源码但非正式独立验收**：前推回代仅用于开发自测；正式验收由同学4用独立参考核对最终S1镜像，页面拓扑/刷新还原/账号切换由同学3/4联验。
66: - **部署**：最终Docker/Windows多算例升级、原平台回归、性能/高可用/安全由同学5/4及组长完成。本机真实PostgreSQL不是最终部署包。
67: - **快照表示**：快照保留数值与提交顺序，按双精度规范化序列化；不承诺保留JSON词法格式(1与1.0等价)。结果上限8192字节，快照服务与列限制512。
68: - 可选越限颜色/曲线比较属于前端呈现，不新增后端协议；不实现自由绘图、电磁暂态或通用电路编辑。
69: - DSH四角色真实复核记录见 [dsh/README.md](dsh/README.md)。

(End of file - total 69 lines)
</content>
```

### 实际结果 · `glob` · `call_01_p438fANaZHV6FVtzHVxM5843`

```text
app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationLoad.java
app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationHistoryRecord.java
app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationHistoryService.java
app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java
app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationHistoryController.java
```

### 实际结果 · `glob` · `call_02_h1J4yNooDztOYStWHKB56179`

```text
app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/install/lts/V4_4_3_0Migration.java
app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/sql/simulation/JdbcSimulationHistoryDao.java
```

## 工具调用 · `bash`

调用 ID：`call_00_djxU9JbSoTEhLnlR7TyG7806`

```text
{
  "description": "List dsh dir and implementation file sizes",
  "command": "ls -la records/sprint-3/B3/20261219-sprint3/dsh/ 2>/dev/null; echo ---; wc -l app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationHistoryController.java app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationHistoryService.java app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/sql/simulation/JdbcSimulationHistoryDao.java app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/install/lts/V4_4_3_0Migration.java app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationLoad.java app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationHistoryRecord.java"
}
```

### 实际结果 · `bash` · `call_00_djxU9JbSoTEhLnlR7TyG7806`

```text
total 0
drwxr-xr-x@  3 chellyma  staff   96 Dec 19 15:34 .
drwxr-xr-x@ 23 chellyma  staff  736 Dec 19 15:34 ..
drwxr-xr-x@  4 chellyma  staff  128 Dec 19 15:34 tester
---
     493 app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java
     116 app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationHistoryController.java
      86 app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationHistoryService.java
      89 app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/sql/simulation/JdbcSimulationHistoryDao.java
      21 app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/install/lts/V4_4_3_0Migration.java
       7 app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationLoad.java
      24 app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationHistoryRecord.java
     836 total
```

## 工具调用 · `glob`

调用 ID：`call_01_gYODiBaGCFqprMBS0xsb9709`

```text
{
  "pattern": "**/{schema-entities.sql,upgrade/lts/4.4.3.0/schema_update.sql}"
}
```

### 实际结果 · `glob` · `call_01_gYODiBaGCFqprMBS0xsb9709`

```text
app/deliverable/edgeruntime/src/dao/src/main/resources/sql/schema-entities.sql
meterials/code/deliverable/core/src/dao/src/main/resources/sql/schema-entities.sql
meterials/code/deliverable/edgeruntime/src/dao/src/main/resources/sql/schema-entities.sql
app/deliverable/core/src/dao/src/main/resources/sql/schema-entities.sql
app/deliverable/core/src/application/src/main/data/upgrade/lts/4.4.3.0/schema_update.sql
app/deliverable/core/src/dao/target/classes/sql/schema-entities.sql
app/deliverable/core/src/application/target/sc-data/upgrade/lts/4.4.3.0/schema_update.sql
app/deliverable/core/src/application/target/sc-data/sql/schema-entities.sql
```

## 工具调用 · `read`

调用 ID：`call_00_SVfq4yN6dJpN1IPUb8kf9131`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java"
}
```

### 实际结果 · `read` · `call_00_SVfq4yN6dJpN1IPUb8kf9131`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.fasterxml.jackson.annotation.JsonInclude;
4: import com.fasterxml.jackson.core.JsonParser;
5: import com.fasterxml.jackson.databind.JsonNode;
6: import com.fasterxml.jackson.databind.ObjectMapper;
7: import com.fasterxml.jackson.databind.node.ObjectNode;
8: import com.sconnect.server.common.data.id.TenantId;
9: import com.sconnect.server.common.data.id.UserId;
10: import com.sconnect.server.common.data.simulation.SimulationHistoryRecord;
11: import com.sconnect.server.common.data.simulation.SimulationLoad;
12: import com.sconnect.server.common.data.simulation.SimulationRunStatus;
13: import com.sconnect.server.service.security.model.SecurityUser;
14: import com.sconnect.server.service.simulation.SimulationClient;
15: import com.sconnect.server.service.simulation.SimulationHistoryService;
16: import org.slf4j.Logger;
17: import org.slf4j.LoggerFactory;
18: import org.springframework.beans.factory.annotation.Autowired;
19: import org.springframework.beans.factory.annotation.Value;
20: import org.springframework.http.HttpHeaders;
21: import org.springframework.http.MediaType;
22: import org.springframework.http.ResponseEntity;
23: import org.springframework.security.access.prepost.PreAuthorize;
24: import org.springframework.security.core.annotation.AuthenticationPrincipal;
25: import org.springframework.web.bind.annotation.PostMapping;
26: import org.springframework.web.bind.annotation.RequestBody;
27: import org.springframework.web.bind.annotation.RequestHeader;
28: import org.springframework.web.bind.annotation.RequestMapping;
29: import org.springframework.web.bind.annotation.RestController;
30: 
31: import java.io.IOException;
32: import java.net.ConnectException;
33: import java.net.URI;
34: import java.net.UnknownHostException;
35: import java.net.http.HttpConnectTimeoutException;
36: import java.net.http.HttpTimeoutException;
37: import java.nio.channels.UnresolvedAddressException;
38: import java.nio.charset.StandardCharsets;
39: import java.time.Clock;
40: import java.time.Duration;
41: import java.util.ArrayList;
42: import java.util.HashSet;
43: import java.util.List;
44: import java.util.Set;
45: import java.util.UUID;
46: 
47: @RestController
48: @RequestMapping("/api/simulation")
49: public class SimulationController {
50:     private static final Logger log = LoggerFactory.getLogger(SimulationController.class);
51:     private static final String TWO_BUS_CASE_ID = SimulationHistoryService.TWO_BUS_CASE_ID;
52:     private static final String THREE_BUS_CASE_ID = SimulationHistoryService.THREE_BUS_CASE_ID;
53:     private static final int MAX_REQUEST_BYTES = 4096;
54:     private static final double DEFAULT_LOAD_FACTOR = 1.0;
55:     private static final double MIN_LOAD_FACTOR = 0.5;
56:     private static final double MAX_LOAD_FACTOR = 1.5;
57:     private static final double MIN_P_MW = 0.0;
58:     private static final double MAX_P_MW = 2.0;
59:     private static final double MIN_Q_MVAR = 0.0;
60:     private static final double MAX_Q_MVAR = 0.6;
61:     private static final Set<String> BUS_IDS_TWO = Set.of("BUS-SLACK", "BUS-LOAD");
62:     private static final Set<String> LINE_IDS_TWO = Set.of("LINE-1");
63:     private static final Set<String> BUS_IDS_THREE = Set.of("BUS-SLACK", "BUS-A", "BUS-B");
64:     private static final Set<String> LINE_IDS_THREE = Set.of("LINE-1", "LINE-2");
65:     private static final Set<String> LOAD_BUS_IDS = Set.of("BUS-A", "BUS-B");
66:     private static final Set<String> DOWNSTREAM_CODES = Set.of(
67:             "INVALID_INPUT", "UNKNOWN_CASE", "PAYLOAD_TOO_LARGE", "UNSUPPORTED_MEDIA_TYPE",
68:             "NOT_CONVERGED", "INTERNAL_ERROR");
69: 
70:     private static final ErrorSpec INVALID_INPUT = new ErrorSpec(400, "INVALID_INPUT", "输入参数错误");
71:     private static final ErrorSpec UNKNOWN_CASE = new ErrorSpec(404, "UNKNOWN_CASE", "算例不存在");
72:     private static final ErrorSpec PAYLOAD_TOO_LARGE = new ErrorSpec(413, "PAYLOAD_TOO_LARGE", "请求体过大");
73:     private static final ErrorSpec UNSUPPORTED_MEDIA_TYPE =
74:             new ErrorSpec(415, "UNSUPPORTED_MEDIA_TYPE", "请求格式错误");
75:     private static final ErrorSpec NOT_CONVERGED = new ErrorSpec(422, "NOT_CONVERGED", "仿真未收敛");
76:     private static final ErrorSpec SIMULATION_BAD_RESPONSE =
77:             new ErrorSpec(502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
78:     private static final ErrorSpec SIMULATION_UNAVAILABLE =
79:             new ErrorSpec(503, "SIMULATION_UNAVAILABLE", "仿真服务不可用");
80:     private static final ErrorSpec SIMULATION_TIMEOUT =
81:             new ErrorSpec(504, "SIMULATION_TIMEOUT", "请求超时");
82: 
83:     @JsonInclude(JsonInclude.Include.NON_NULL)
84:     public record RunResponse(UUID runId, String caseId, Double loadFactor, List<SimulationLoad> loads,
85:                               boolean converged, List<BusResult> buses, List<LineResult> lines) {
86:     }
87: 
88:     public record BusResult(String id, double voltagePu) {
89:     }
90: 
91:     public record LineResult(String id, double loadingPercent) {
92:     }
93: 
94:     public record ErrorResponse(ErrorDetail error) {
95:     }
96: 
97:     public record ErrorDetail(String code, String message) {
98:     }
99: 
100:     private record ErrorSpec(int status, String code, String message) {
101:     }
102: 
103:     private record ValidatedRequest(String caseId, Double loadFactor, boolean explicitLoadFactor,
104:                                     List<SimulationLoad> loads, String loadsJson) {
105:     }
106: 
107:     private record RequestValidation(ValidatedRequest request, ErrorSpec error) {
108:         static RequestValidation accepted(ValidatedRequest request) {
109:             return new RequestValidation(request, null);
110:         }
111: 
112:         static RequestValidation rejected(ErrorSpec error) {
113:             return new RequestValidation(null, error);
114:         }
115:     }
116: 
117:     private sealed interface Outcome permits SuccessOutcome, FailureOutcome {
118:     }
119: 
120:     private record SuccessOutcome(ResponseEntity<?> response, String resultJson) implements Outcome {
121:     }
122: 
123:     private record FailureOutcome(ResponseEntity<?> response, SimulationRunStatus status) implements Outcome {
124:     }
125: 
126:     private final SimulationClient client;
127:     private final ObjectMapper mapper;
128:     private final SimulationHistoryService historyService;
129:     private final Clock clock;
130: 
131:     @Autowired
132:     public SimulationController(ObjectMapper mapper, SimulationHistoryService historyService,
133:             @Value("${simulation.endpoint:http://simulation:8080/simulate}") URI endpoint,
134:             @Value("${simulation.connect-timeout-ms:2000}") int connectMs,
135:             @Value("${simulation.request-timeout-ms:5000}") int requestMs) {
136:         this(mapper, historyService, endpoint, connectMs, requestMs, Clock.systemUTC());
137:     }
138: 
139:     SimulationController(ObjectMapper mapper, SimulationHistoryService historyService,
140:             URI endpoint, int connectMs, int requestMs, Clock clock) {
141:         this.mapper = mapper;
142:         this.historyService = historyService;
143:         this.client = new SimulationClient(endpoint, Duration.ofMillis(connectMs), Duration.ofMillis(requestMs));
144:         this.clock = clock;
145:     }
146: 
147:     @PostMapping("/run")
148:     @PreAuthorize("hasAuthority('SIMULATION_ENGINEER') and principal.id != null and principal.tenantId != null and !principal.tenantId.isNullUid()")
149:     public ResponseEntity<?> run(
150:             @RequestHeader(value = HttpHeaders.CONTENT_TYPE, required = false) String contentType,
151:             @RequestBody(required = false) byte[] input,
152:             @AuthenticationPrincipal SecurityUser user) {
153:         if (!isJson(contentType)) {
154:             return error(UNSUPPORTED_MEDIA_TYPE);
155:         }
156:         return handle(input, user.getTenantId(), user.getId());
157:     }
158: 
159:     ResponseEntity<?> handle(byte[] input, TenantId tenantId, UserId userId) {
160:         if (input == null || input.length == 0) {
161:             return error(INVALID_INPUT);
162:         }
163:         if (input.length > MAX_REQUEST_BYTES) {
164:             return error(PAYLOAD_TOO_LARGE);
165:         }
166: 
167:         JsonNode request = parseStrictJson(input);
168:         RequestValidation validation = validateRequest(request);
169:         if (validation.error() != null) {
170:             return error(validation.error());
171:         }
172:         ValidatedRequest validated = validation.request();
173: 
174:         ObjectNode internalRequest = mapper.createObjectNode().put("caseId", validated.caseId());
175:         if (validated.explicitLoadFactor()) {
176:             internalRequest.put("loadFactor", validated.loadFactor());
177:         } else if (validated.loads() != null) {
178:             internalRequest.set("loads", mapper.valueToTree(validated.loads()));
179:         }
180: 
181:         UUID runId = UUID.randomUUID();
182:         long createdAt = clock.millis();
183:         logAccepted(runId);
184:         long startedNanos = System.nanoTime();
185:         Outcome outcome;
186:         try {
187:             SimulationClient.Response response = client.run(internalRequest.toString());
188:             outcome = mapResponse(response, runId, validated);
189:         } catch (HttpTimeoutException e) {
190:             logDownstreamFailure(runId, failureType(e), startedNanos);
191:             outcome = failure(SIMULATION_TIMEOUT);
192:         } catch (InterruptedException e) {
193:             Thread.currentThread().interrupt();
194:             logDownstreamFailure(runId, "INTERRUPTED", startedNanos);
195:             outcome = failure(SIMULATION_UNAVAILABLE);
196:         } catch (IOException e) {
197:             String type = failureType(e);
198:             logDownstreamFailure(runId, type, startedNanos);
199:             outcome = failure("CONNECT_TIMEOUT".equals(type) ? SIMULATION_TIMEOUT : SIMULATION_UNAVAILABLE);
200:         } catch (RuntimeException e) {
201:             logDownstreamFailure(runId, "RESPONSE_PROCESSING_ERROR", startedNanos);
202:             outcome = failure(SIMULATION_BAD_RESPONSE);
203:         }
204:         return finish(outcome, runId, createdAt, validated, tenantId, userId);
205:     }
206: 
207:     private RequestValidation validateRequest(JsonNode request) {
208:         if (request == null || !request.isObject() || !request.has("caseId") || !request.get("caseId").isTextual()) {
209:             return RequestValidation.rejected(INVALID_INPUT);
210:         }
211:         String caseId = request.get("caseId").textValue();
212:         if (caseId.isBlank()) {
213:             return RequestValidation.rejected(INVALID_INPUT);
214:         }
215: 
216:         if (TWO_BUS_CASE_ID.equals(caseId)) {
217:             if (!((request.size() == 1 && request.has("caseId"))
218:                     || (request.size() == 2 && request.has("caseId") && request.has("loadFactor")))) {
219:                 return RequestValidation.rejected(INVALID_INPUT);
220:             }
221:             double factor = DEFAULT_LOAD_FACTOR;
222:             boolean explicit = request.has("loadFactor");
223:             if (explicit) {
224:                 Double parsed = finiteNumber(request.get("loadFactor"));
225:                 if (parsed == null || parsed < MIN_LOAD_FACTOR || parsed > MAX_LOAD_FACTOR) {
226:                     return RequestValidation.rejected(INVALID_INPUT);
227:                 }
228:                 factor = parsed;
229:             }
230:             return RequestValidation.accepted(
231:                     new ValidatedRequest(TWO_BUS_CASE_ID, factor, explicit, null, null));
232:         }
233: 
234:         if (THREE_BUS_CASE_ID.equals(caseId)) {
235:             if (request.size() != 2 || !request.has("loads")) {
236:                 return RequestValidation.rejected(INVALID_INPUT);
237:             }
238:             List<SimulationLoad> loads = loads(request.get("loads"));
239:             if (loads == null) {
240:                 return RequestValidation.rejected(INVALID_INPUT);
241:             }
242:             return RequestValidation.accepted(new ValidatedRequest(
243:                     THREE_BUS_CASE_ID, null, false, loads, mapper.valueToTree(loads).toString()));
244:         }
245: 
246:         // Preserve G0 v2's 404 for an ordinary unknown case. A payload carrying multi-case fields is a
247:         // malformed draft request and is rejected before dispatch as required by the Sprint 3 draft.
248:         if (request.has("loads") || !(request.size() == 1 || (request.size() == 2 && request.has("loadFactor")))) {
249:             return RequestValidation.rejected(INVALID_INPUT);
250:         }
251:         return RequestValidation.rejected(UNKNOWN_CASE);
252:     }
253: 
254:     private List<SimulationLoad> loads(JsonNode records) {
255:         if (records == null || !records.isArray() || records.size() != LOAD_BUS_IDS.size()) {
256:             return null;
257:         }
258:         List<SimulationLoad> loads = new ArrayList<>(records.size());
259:         Set<String> ids = new HashSet<>();
260:         for (JsonNode record : records) {
261:             if (!hasExactFields(record, "busId", "pMw", "qMvar") || !record.get("busId").isTextual()) {
262:                 return null;
263:             }
264:             String busId = record.get("busId").textValue();
265:             Double pMw = finiteNumber(record.get("pMw"));
266:             Double qMvar = finiteNumber(record.get("qMvar"));
267:             if (!LOAD_BUS_IDS.contains(busId) || !ids.add(busId) || pMw == null || qMvar == null
268:                     || pMw < MIN_P_MW || pMw > MAX_P_MW || qMvar < MIN_Q_MVAR || qMvar > MAX_Q_MVAR) {
269:                 return null;
270:             }
271:             loads.add(new SimulationLoad(busId, pMw, qMvar));
272:         }
273:         return ids.equals(LOAD_BUS_IDS) ? loads : null;
274:     }
275: 
276:     private Outcome mapResponse(SimulationClient.Response response, UUID runId, ValidatedRequest request) {
277:         int status = response.statusCode();
278:         if (status == 200) {
279:             return success(response.body(), runId, request);
280:         }
281:         if (status == 503) {
282:             return failure(SIMULATION_UNAVAILABLE);
283:         }
284:         if (status == 500) {
285:             return failure(SIMULATION_BAD_RESPONSE);
286:         }
287: 
288:         String code = controlledDownstreamCode(response.body());
289:         if (status == 400 && "INVALID_INPUT".equals(code)) {
290:             return failure(INVALID_INPUT);
291:         }
292:         if (status == 404 && "UNKNOWN_CASE".equals(code)) {
293:             return failure(UNKNOWN_CASE);
294:         }
295:         if (status == 413 && "PAYLOAD_TOO_LARGE".equals(code)) {
296:             return failure(PAYLOAD_TOO_LARGE);
297:         }
298:         if (status == 415 && "UNSUPPORTED_MEDIA_TYPE".equals(code)) {
299:             return failure(UNSUPPORTED_MEDIA_TYPE);
300:         }
301:         if (status == 422 && "NOT_CONVERGED".equals(code)) {
302:             return failure(NOT_CONVERGED);
303:         }
304:         return failure(SIMULATION_BAD_RESPONSE);
305:     }
306: 
307:     private Outcome success(String body, UUID runId, ValidatedRequest request) {
308:         JsonNode result = parseStrictJson(body.getBytes(StandardCharsets.UTF_8));
309:         if (!hasExactFields(result, "caseId", "converged", "buses", "lines")
310:                 || !request.caseId().equals(result.path("caseId").textValue())
311:                 || !result.path("converged").isBoolean()
312:                 || !result.path("converged").booleanValue()) {
313:             return failure(SIMULATION_BAD_RESPONSE);
314:         }
315:         boolean threeBus = THREE_BUS_CASE_ID.equals(request.caseId());
316:         List<BusResult> buses = buses(result.get("buses"), threeBus ? BUS_IDS_THREE : BUS_IDS_TWO);
317:         List<LineResult> lines = lines(result.get("lines"), threeBus ? LINE_IDS_THREE : LINE_IDS_TWO);
318:         if (buses == null || lines == null) {
319:             return failure(SIMULATION_BAD_RESPONSE);
320:         }
321:         RunResponse response = new RunResponse(runId, request.caseId(), request.loadFactor(), request.loads(),
322:                 true, buses, lines);
323:         return new SuccessOutcome(ResponseEntity.ok(response), mapper.valueToTree(response).toString());
324:     }
325: 
326:     private FailureOutcome failure(ErrorSpec error) {
327:         return new FailureOutcome(error(error), SimulationRunStatus.valueOf(error.code()));
328:     }
329: 
330:     private ResponseEntity<?> finish(Outcome outcome, UUID runId, long createdAt, ValidatedRequest request,
331:                                      TenantId tenantId, UserId userId) {
332:         if (outcome instanceof SuccessOutcome success) {
333:             historyService.save(new SimulationHistoryRecord(runId, tenantId.getId(), userId.getId(), request.caseId(),
334:                     request.loadFactor(), request.loadsJson(), createdAt, SimulationRunStatus.SUCCESS,
335:                     success.resultJson(), null));
336:             logCompleted(runId, success.response());
337:             return success.response();
338:         }
339:         FailureOutcome failure = (FailureOutcome) outcome;
340:         historyService.save(new SimulationHistoryRecord(runId, tenantId.getId(), userId.getId(), request.caseId(),
341:                 request.loadFactor(), request.loadsJson(), createdAt, failure.status(), null,
342:                 failure.status().name()));
343:         logCompleted(runId, failure.response());
344:         return failure.response();
345:     }
346: 
347:     private List<BusResult> buses(JsonNode records, Set<String> expectedIds) {
348:         if (records == null || !records.isArray() || records.size() != expectedIds.size()) {
349:             return null;
350:         }
351:         List<BusResult> buses = new ArrayList<>(records.size());
352:         Set<String> ids = new HashSet<>();
353:         for (JsonNode record : records) {
354:             if (!hasExactFields(record, "id", "voltagePu") || !record.get("id").isTextual()) {
355:                 return null;
356:             }
357:             String id = record.get("id").textValue();
358:             Double value = finiteNumber(record.get("voltagePu"));
359:             if (!expectedIds.contains(id) || !ids.add(id) || value == null) {
360:                 return null;
361:             }
362:             buses.add(new BusResult(id, value));
363:         }
364:         return ids.equals(expectedIds) ? buses : null;
365:     }
366: 
367:     private List<LineResult> lines(JsonNode records, Set<String> expectedIds) {
368:         if (records == null || !records.isArray() || records.size() != expectedIds.size()) {
369:             return null;
370:         }
371:         List<LineResult> lines = new ArrayList<>(records.size());
372:         Set<String> ids = new HashSet<>();
373:         for (JsonNode record : records) {
374:             if (!hasExactFields(record, "id", "loadingPercent") || !record.get("id").isTextual()) {
375:                 return null;
376:             }
377:             String id = record.get("id").textValue();
378:             Double value = finiteNumber(record.get("loadingPercent"));
379:             if (!expectedIds.contains(id) || !ids.add(id) || value == null) {
380:                 return null;
381:             }
382:             lines.add(new LineResult(id, value));
383:         }
384:         return ids.equals(expectedIds) ? lines : null;
385:     }
386: 
387:     private boolean hasExactFields(JsonNode node, String... expected) {
388:         if (node == null || !node.isObject() || node.size() != expected.length) {
389:             return false;
390:         }
391:         for (String field : expected) {
392:             if (!node.has(field)) {
393:                 return false;
394:             }
395:         }
396:         return true;
397:     }
398: 
399:     private boolean isJson(String contentType) {
400:         if (contentType == null || contentType.isBlank()) {
401:             return false;
402:         }
403:         try {
404:             return MediaType.parseMediaType(contentType).equalsTypeAndSubtype(MediaType.APPLICATION_JSON);
405:         } catch (IllegalArgumentException e) {
406:             return false;
407:         }
408:     }
409: 
410:     private Double finiteNumber(JsonNode node) {
411:         if (node == null || !node.isNumber()) {
412:             return null;
413:         }
414:         double value = node.doubleValue();
415:         return Double.isFinite(value) ? value : null;
416:     }
417: 
418:     private String controlledDownstreamCode(String body) {
419:         if (body.length() > MAX_REQUEST_BYTES) {
420:             return null;
421:         }
422:         JsonNode root = parseStrictJson(body.getBytes(StandardCharsets.UTF_8));
423:         JsonNode code = root == null ? null : root.path("error").path("code");
424:         if (code == null || !code.isTextual() || !DOWNSTREAM_CODES.contains(code.textValue())) {
425:             return null;
426:         }
427:         return code.textValue();
428:     }
429: 
430:     private JsonNode parseStrictJson(byte[] input) {
431:         try (JsonParser parser = mapper.getFactory().createParser(input)) {
432:             parser.enable(JsonParser.Feature.STRICT_DUPLICATE_DETECTION);
433:             JsonNode node = mapper.readTree(parser);
434:             return node != null && parser.nextToken() == null ? node : null;
435:         } catch (IOException | RuntimeException e) {
436:             return null;
437:         }
438:     }
439: 
440:     private ResponseEntity<ErrorResponse> error(ErrorSpec error) {
441:         return ResponseEntity.status(error.status()).body(
442:                 new ErrorResponse(new ErrorDetail(error.code(), error.message())));
443:     }
444: 
445:     private void logAccepted(UUID runId) {
446:         log.info("Simulation run accepted: runId={}", runId);
447:     }
448: 
449:     private void logCompleted(UUID runId, ResponseEntity<?> response) {
450:         String code = response.getBody() instanceof ErrorResponse error ? error.error().code() : "OK";
451:         log.info("Simulation run completed: runId={}, status={}, code={}",
452:                 runId, response.getStatusCode().value(), code);
453:     }
454: 
455:     private void logDownstreamFailure(UUID runId, String failureType, long startedNanos) {
456:         log.warn("Simulation run downstream failure: runId={}, failureType={}, elapsedMs={}", runId, failureType,
457:                 Duration.ofNanos(System.nanoTime() - startedNanos).toMillis());
458:     }
459: 
460:     static String failureType(Throwable failure) {
461:         if (failure instanceof HttpConnectTimeoutException) {
462:             return "CONNECT_TIMEOUT";
463:         }
464:         if (failure instanceof HttpTimeoutException) {
465:             return "REQUEST_TIMEOUT";
466:         }
467:         for (Throwable current = failure; current != null; current = current.getCause()) {
468:             if (current instanceof UnknownHostException || current instanceof UnresolvedAddressException) {
469:                 return "DNS_RESOLUTION_FAILED";
470:             }
471:             if (current instanceof java.net.NoRouteToHostException) {
472:                 return "NO_ROUTE_TO_HOST";
473:             }
474:             if (current instanceof ConnectException) {
475:                 String message = current.getMessage();
476:                 if (message != null) {
477:                     String normalized = message.toLowerCase(java.util.Locale.ROOT);
478:                     if (normalized.contains("timed out") || normalized.contains("timeout")) {
479:                         return "CONNECT_TIMEOUT";
480:                     }
481:                     if (!normalized.contains("refused")) {
482:                         return "CONNECTION_FAILED";
483:                     }
484:                 }
485:                 return "CONNECTION_REFUSED";
486:             }
487:             if (current.getCause() == current) {
488:                 break;
489:             }
490:         }
491:         return "IO_FAILURE";
492:     }
493: }

(End of file - total 493 lines)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_01_9WjT7bbrknhjdLtKswDp4574`

```text
{
  "description": "Inspect dsh evidence subdirectory",
  "command": "find records/sprint-3/B3/20261219-sprint3/dsh -type f -maxdepth 3 -exec ls -la {} \\;"
}
```

### 实际结果 · `bash` · `call_01_9WjT7bbrknhjdLtKswDp4574`

```text
-rw-r--r--@ 1 chellyma  staff  830 Dec 19 15:34 records/sprint-3/B3/20261219-sprint3/dsh/tester/module-tests.stdout.txt
-rw-r--r--@ 1 chellyma  staff  0 Dec 19 15:34 records/sprint-3/B3/20261219-sprint3/dsh/tester/module-tests.stderr.txt
```

## 工具调用 · `read`

调用 ID：`call_00_w6P4hIjsg4xXEP4zblIy1327`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationHistoryController.java"
}
```

## 工具调用 · `read`

调用 ID：`call_01_kLcgXTl2WbRTS4KaLUcS7274`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationHistoryService.java"
}
```

## 工具调用 · `read`

调用 ID：`call_02_WuUSXRmc4UVkgz1euP4s1564`

```text
{
  "file_path": "app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/sql/simulation/JdbcSimulationHistoryDao.java"
}
```

## 工具调用 · `read`

调用 ID：`call_03_uZmK9oYTq3qeCrQ2QdA20465`

```text
{
  "file_path": "app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationLoad.java"
}
```

## 工具调用 · `read`

调用 ID：`call_04_pcsgTmDSB6dAfMQJMty30596`

```text
{
  "file_path": "app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationHistoryRecord.java"
}
```

## 工具调用 · `read`

调用 ID：`call_05_z5nLDC0h9nXCai9vRs5r6422`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/install/lts/V4_4_3_0Migration.java"
}
```

### 实际结果 · `read` · `call_00_w6P4hIjsg4xXEP4zblIy1327`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationHistoryController.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.fasterxml.jackson.annotation.JsonInclude;
4: import com.fasterxml.jackson.core.JsonProcessingException;
5: import com.fasterxml.jackson.databind.JsonNode;
6: import com.fasterxml.jackson.databind.ObjectMapper;
7: import com.sconnect.server.common.data.page.PageData;
8: import com.sconnect.server.common.data.simulation.SimulationHistoryRecord;
9: import com.sconnect.server.common.data.simulation.SimulationRunStatus;
10: import com.sconnect.server.service.security.model.SecurityUser;
11: import com.sconnect.server.service.simulation.SimulationHistoryService;
12: import org.springframework.http.HttpStatus;
13: import org.springframework.http.ResponseEntity;
14: import org.springframework.security.access.prepost.PreAuthorize;
15: import org.springframework.security.core.annotation.AuthenticationPrincipal;
16: import org.springframework.web.bind.annotation.GetMapping;
17: import org.springframework.web.bind.annotation.PathVariable;
18: import org.springframework.web.bind.annotation.RequestMapping;
19: import org.springframework.web.bind.annotation.RequestParam;
20: import org.springframework.web.bind.annotation.RestController;
21: 
22: import java.time.Instant;
23: import java.util.ArrayList;
24: import java.util.List;
25: import java.util.UUID;
26: 
27: @RestController
28: @RequestMapping("/api/simulation/history")
29: public class SimulationHistoryController {
30:     private static final String ENGINEER_ACCESS =
31:             "hasAuthority('SIMULATION_ENGINEER') and principal.id != null and principal.tenantId != null and !principal.tenantId.isNullUid()";
32: 
33:     @JsonInclude(JsonInclude.Include.NON_NULL)
34:     public record HistoryItem(UUID runId, String caseId, Double loadFactor, JsonNode loads, String createdAt,
35:                               SimulationRunStatus status, String errorCode) {
36:     }
37: 
38:     @JsonInclude(JsonInclude.Include.NON_NULL)
39:     public record HistoryDetail(UUID runId, String caseId, Double loadFactor, JsonNode loads, String createdAt,
40:                                 SimulationRunStatus status, String errorCode, JsonNode result) {
41:     }
42: 
43:     public record HistoryPage(List<HistoryItem> data, long totalElements, int totalPages, boolean hasNext) {
44:     }
45: 
46:     private final SimulationHistoryService historyService;
47:     private final ObjectMapper mapper;
48: 
49:     public SimulationHistoryController(SimulationHistoryService historyService, ObjectMapper mapper) {
50:         this.historyService = historyService;
51:         this.mapper = mapper;
52:     }
53: 
54:     @GetMapping
55:     @PreAuthorize(ENGINEER_ACCESS)
56:     public ResponseEntity<?> list(
57:             @RequestParam(defaultValue = "0") int page,
58:             @RequestParam(defaultValue = "20") int pageSize,
59:             @AuthenticationPrincipal SecurityUser user) {
60:         if (page < 0 || pageSize < 1 || pageSize > SimulationHistoryService.MAX_PAGE_SIZE) {
61:             return error(HttpStatus.BAD_REQUEST, "INVALID_INPUT", "输入参数错误");
62:         }
63:         PageData<SimulationHistoryRecord> records = historyService.findOwnedPage(
64:                 user.getTenantId(), user.getId(), page, pageSize);
65:         try {
66:             List<HistoryItem> items = new ArrayList<>(records.getData().size());
67:             for (SimulationHistoryRecord record : records.getData()) {
68:                 items.add(item(record));
69:             }
70:             return ResponseEntity.ok(new HistoryPage(items, records.getTotalElements(), records.getTotalPages(), records.hasNext()));
71:         } catch (JsonProcessingException e) {
72:             return error(HttpStatus.INTERNAL_SERVER_ERROR, "HISTORY_RESULT_INVALID", "历史结果无效");
73:         }
74:     }
75: 
76:     @GetMapping("/{runId}")
77:     @PreAuthorize(ENGINEER_ACCESS)
78:     public ResponseEntity<?> detail(@PathVariable String runId, @AuthenticationPrincipal SecurityUser user) {
79:         UUID id;
80:         try {
81:             id = UUID.fromString(runId);
82:             if (!id.toString().equalsIgnoreCase(runId)) {
83:                 return error(HttpStatus.BAD_REQUEST, "INVALID_INPUT", "输入参数错误");
84:             }
85:         } catch (IllegalArgumentException e) {
86:             return error(HttpStatus.BAD_REQUEST, "INVALID_INPUT", "输入参数错误");
87:         }
88:         SimulationHistoryRecord record = historyService.findOwned(user.getTenantId(), user.getId(), id);
89:         if (record == null) {
90:             return error(HttpStatus.NOT_FOUND, "HISTORY_NOT_FOUND", "历史记录不存在");
91:         }
92:         try {
93:             JsonNode result = record.resultJson() == null ? null : mapper.readTree(record.resultJson());
94:             JsonNode loads = record.loadsJson() == null ? null : mapper.readTree(record.loadsJson());
95:             return ResponseEntity.ok(new HistoryDetail(record.runId(), record.caseId(), record.loadFactor(), loads,
96:                     time(record), record.status(), record.errorCode(), result));
97:         } catch (JsonProcessingException e) {
98:             return error(HttpStatus.INTERNAL_SERVER_ERROR, "HISTORY_RESULT_INVALID", "历史结果无效");
99:         }
100:     }
101: 
102:     private HistoryItem item(SimulationHistoryRecord record) throws JsonProcessingException {
103:         JsonNode loads = record.loadsJson() == null ? null : mapper.readTree(record.loadsJson());
104:         return new HistoryItem(record.runId(), record.caseId(), record.loadFactor(), loads,
105:                 time(record), record.status(), record.errorCode());
106:     }
107: 
108:     private String time(SimulationHistoryRecord record) {
109:         return Instant.ofEpochMilli(record.createdAt()).toString();
110:     }
111: 
112:     private ResponseEntity<SimulationController.ErrorResponse> error(HttpStatus status, String code, String message) {
113:         return ResponseEntity.status(status).body(
114:                 new SimulationController.ErrorResponse(new SimulationController.ErrorDetail(code, message)));
115:     }
116: }

(End of file - total 116 lines)
</content>
```

### 实际结果 · `read` · `call_01_kLcgXTl2WbRTS4KaLUcS7274`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationHistoryService.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.service.simulation;
2: 
3: import com.sconnect.server.common.data.id.TenantId;
4: import com.sconnect.server.common.data.id.UserId;
5: import com.sconnect.server.common.data.page.PageData;
6: import com.sconnect.server.common.data.simulation.SimulationHistoryRecord;
7: import com.sconnect.server.common.data.simulation.SimulationRunStatus;
8: import com.sconnect.server.dao.simulation.SimulationHistoryDao;
9: import org.springframework.stereotype.Service;
10: 
11: import java.nio.charset.StandardCharsets;
12: import java.util.Objects;
13: import java.util.UUID;
14: 
15: @Service
16: public class SimulationHistoryService {
17:     public static final int MAX_PAGE_SIZE = 100;
18:     public static final int MAX_RESULT_BYTES = 8192;
19:     public static final int MAX_LOADS_BYTES = 512;
20:     public static final String TWO_BUS_CASE_ID = "two-bus-20kv-v1";
21:     public static final String THREE_BUS_CASE_ID = "three-bus-20kv-v1";
22: 
23:     private final SimulationHistoryDao historyDao;
24: 
25:     public SimulationHistoryService(SimulationHistoryDao historyDao) {
26:         this.historyDao = historyDao;
27:     }
28: 
29:     public void save(SimulationHistoryRecord record) {
30:         Objects.requireNonNull(record, "record");
31:         Objects.requireNonNull(record.runId(), "runId");
32:         Objects.requireNonNull(record.tenantId(), "tenantId");
33:         Objects.requireNonNull(record.userId(), "userId");
34:         Objects.requireNonNull(record.caseId(), "caseId");
35:         Objects.requireNonNull(record.status(), "status");
36:         if (TWO_BUS_CASE_ID.equals(record.caseId())) {
37:             if (record.loadFactor() == null || !Double.isFinite(record.loadFactor())
38:                     || record.loadFactor() < 0.5 || record.loadFactor() > 1.5 || record.loadsJson() != null) {
39:                 throw new IllegalArgumentException("Invalid two-bus history input");
40:             }
41:         } else if (THREE_BUS_CASE_ID.equals(record.caseId())) {
42:             if (record.loadFactor() != null || record.loadsJson() == null || record.loadsJson().isBlank()
43:                     || record.loadsJson().getBytes(StandardCharsets.UTF_8).length > MAX_LOADS_BYTES) {
44:                 throw new IllegalArgumentException("Invalid three-bus history input");
45:             }
46:         } else {
47:             throw new IllegalArgumentException("Unsupported history case");
48:         }
49:         if (record.status() == SimulationRunStatus.SUCCESS) {
50:             if (record.resultJson() == null || record.errorCode() != null
51:                     || record.resultJson().getBytes(StandardCharsets.UTF_8).length > MAX_RESULT_BYTES) {
52:                 throw new IllegalArgumentException("Invalid success history");
53:             }
54:         } else if (record.resultJson() != null || !record.status().name().equals(record.errorCode())) {
55:             throw new IllegalArgumentException("Invalid failure history");
56:         }
57:         try {
58:             historyDao.save(record);
59:         } catch (RuntimeException e) {
60:             // Do not let constraint names or raw database messages reach the platform's generic error mapping.
61:             throw new SimulationHistoryPersistenceException(e);
62:         }
63:     }
64: 
65:     public SimulationHistoryRecord findOwned(TenantId tenantId, UserId userId, UUID runId) {
66:         validateIdentity(tenantId, userId);
67:         Objects.requireNonNull(runId, "runId");
68:         return historyDao.findOwned(tenantId.getId(), userId.getId(), runId);
69:     }
70: 
71:     public PageData<SimulationHistoryRecord> findOwnedPage(TenantId tenantId, UserId userId, int page, int pageSize) {
72:         validateIdentity(tenantId, userId);
73:         if (page < 0 || pageSize < 1 || pageSize > MAX_PAGE_SIZE) {
74:             throw new IllegalArgumentException("Invalid history page");
75:         }
76:         return historyDao.findOwnedPage(tenantId.getId(), userId.getId(), page, pageSize);
77:     }
78: 
79:     private void validateIdentity(TenantId tenantId, UserId userId) {
80:         Objects.requireNonNull(tenantId, "tenantId");
81:         Objects.requireNonNull(userId, "userId");
82:         if (tenantId.isNullUid() || userId.isNullUid()) {
83:             throw new IllegalArgumentException("Invalid history identity");
84:         }
85:     }
86: }

(End of file - total 86 lines)
</content>
```

### 实际结果 · `read` · `call_02_WuUSXRmc4UVkgz1euP4s1564`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/sql/simulation/JdbcSimulationHistoryDao.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.dao.sql.simulation;
2: 
3: import com.sconnect.server.common.data.page.PageData;
4: import com.sconnect.server.common.data.simulation.SimulationHistoryRecord;
5: import com.sconnect.server.common.data.simulation.SimulationRunStatus;
6: import com.sconnect.server.dao.simulation.SimulationHistoryDao;
7: import org.springframework.jdbc.core.JdbcTemplate;
8: import org.springframework.stereotype.Repository;
9: import org.springframework.transaction.annotation.Transactional;
10: 
11: import java.sql.ResultSet;
12: import java.sql.SQLException;
13: import java.util.List;
14: import java.util.UUID;
15: 
16: @Repository
17: public class JdbcSimulationHistoryDao implements SimulationHistoryDao {
18: 
19:     private static final String INSERT = """
20:             INSERT INTO simulation_history
21:                 (run_id, tenant_id, user_id, case_id, load_factor, loads_json, created_at, status, result_json, error_code)
22:             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
23:             """;
24: 
25:     private static final String SELECT_OWNED = """
26:             SELECT run_id, tenant_id, user_id, case_id, load_factor, loads_json, created_at, status, result_json, error_code
27:             FROM simulation_history
28:             WHERE tenant_id = ? AND user_id = ? AND run_id = ?
29:             """;
30: 
31:     private static final String SELECT_PAGE = """
32:             SELECT run_id, tenant_id, user_id, case_id, load_factor, loads_json, created_at, status, result_json, error_code
33:             FROM simulation_history
34:             WHERE tenant_id = ? AND user_id = ?
35:             ORDER BY created_at DESC, run_id DESC
36:             LIMIT ? OFFSET ?
37:             """;
38: 
39:     private static final String COUNT_OWNED = """
40:             SELECT COUNT(*) FROM simulation_history WHERE tenant_id = ? AND user_id = ?
41:             """;
42: 
43:     private final JdbcTemplate jdbcTemplate;
44: 
45:     public JdbcSimulationHistoryDao(JdbcTemplate jdbcTemplate) {
46:         this.jdbcTemplate = jdbcTemplate;
47:     }
48: 
49:     @Override
50:     @Transactional
51:     public void save(SimulationHistoryRecord record) {
52:         jdbcTemplate.update(INSERT,
53:                 record.runId(), record.tenantId(), record.userId(), record.caseId(),
54:                 record.loadFactor(), record.loadsJson(), record.createdAt(), record.status().name(),
55:                 record.resultJson(), record.errorCode());
56:     }
57: 
58:     @Override
59:     public SimulationHistoryRecord findOwned(UUID tenantId, UUID userId, UUID runId) {
60:         List<SimulationHistoryRecord> rows = jdbcTemplate.query(SELECT_OWNED, this::mapRow, tenantId, userId, runId);
61:         return rows.isEmpty() ? null : rows.get(0);
62:     }
63: 
64:     @Override
65:     public PageData<SimulationHistoryRecord> findOwnedPage(UUID tenantId, UUID userId, int page, int pageSize) {
66:         Long count = jdbcTemplate.queryForObject(COUNT_OWNED, Long.class, tenantId, userId);
67:         long totalElements = count == null ? 0 : count;
68:         int totalPages = totalElements == 0 ? 0 : Math.toIntExact((totalElements + pageSize - 1) / pageSize);
69:         long offset = Math.multiplyExact((long) page, pageSize);
70:         List<SimulationHistoryRecord> data = offset >= totalElements
71:                 ? List.of()
72:                 : jdbcTemplate.query(SELECT_PAGE, this::mapRow, tenantId, userId, pageSize, offset);
73:         return new PageData<>(data, totalPages, totalElements, (long) page + 1 < totalPages);
74:     }
75: 
76:     private SimulationHistoryRecord mapRow(ResultSet rs, int rowNum) throws SQLException {
77:         return new SimulationHistoryRecord(
78:                 rs.getObject("run_id", UUID.class),
79:                 rs.getObject("tenant_id", UUID.class),
80:                 rs.getObject("user_id", UUID.class),
81:                 rs.getString("case_id"),
82:                 rs.getObject("load_factor", Double.class),
83:                 rs.getString("loads_json"),
84:                 rs.getLong("created_at"),
85:                 SimulationRunStatus.valueOf(rs.getString("status")),
86:                 rs.getString("result_json"),
87:                 rs.getString("error_code"));
88:     }
89: }

(End of file - total 89 lines)
</content>
```

### 实际结果 · `read` · `call_03_uZmK9oYTq3qeCrQ2QdA20465`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationLoad.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.common.data.simulation;
2: 
3: import java.io.Serializable;
4: 
5: /** One load snapshot for the fixed three-bus case. Values are independent active/reactive demands. */
6: public record SimulationLoad(String busId, double pMw, double qMvar) implements Serializable {
7: }

(End of file - total 7 lines)
</content>
```

### 实际结果 · `read` · `call_04_pcsgTmDSB6dAfMQJMty30596`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/simulation/SimulationHistoryRecord.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.common.data.simulation;
2: 
3: import java.io.Serializable;
4: import java.util.UUID;
5: 
6: /** Persisted outcome of an accepted simulation request. Rejected requests never reach this model. */
7: public record SimulationHistoryRecord(
8:         UUID runId,
9:         UUID tenantId,
10:         UUID userId,
11:         String caseId,
12:         Double loadFactor,
13:         String loadsJson,
14:         long createdAt,
15:         SimulationRunStatus status,
16:         String resultJson,
17:         String errorCode) implements Serializable {
18: 
19:     /** Two-bus source compatibility for the immutable magnitude snapshot persisted since Sprint 2. */
20:     public SimulationHistoryRecord(UUID runId, UUID tenantId, UUID userId, String caseId, double loadFactor,
21:                                    long createdAt, SimulationRunStatus status, String resultJson, String errorCode) {
22:         this(runId, tenantId, userId, caseId, loadFactor, null, createdAt, status, resultJson, errorCode);
23:     }
24: }

(End of file - total 24 lines)
</content>
```

### 实际结果 · `read` · `call_05_z5nLDC0h9nXCai9vRs5r6422`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/install/lts/V4_4_3_0Migration.java</path>
<type>file</type>
<content>
1: // SPDX-FileCopyrightText: Copyright ThingsBoard, Inc.
2: // SPDX-License-Identifier: BUSL-1.1
3: package com.sconnect.server.service.install.lts;
4: 
5: import com.sconnect.server.queue.util.ScCoreComponent;
6: import org.springframework.stereotype.Component;
7: 
8: /**
9:  * Registers the Sprint 3 history evolution in the normal upgrade range from the merged 4.4.2 schema.
10:  * Existing two-bus rows remain unchanged; three-bus snapshots use the nullable loads_json column while the
11:  * database check keeps exactly one model input non-null. The DDL is idempotent for retry before version stamping.
12:  */
13: @Component
14: @ScCoreComponent
15: public class V4_4_3_0Migration implements Migration {
16: 
17:     @Override
18:     public String getVersion() {
19:         return "4.4.3.0";
20:     }
21: }

(End of file - total 21 lines)
</content>
```

## 工具调用 · `read`

调用 ID：`call_00_ZX3ft5PfFncKAFPHLN4W7943`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/data/upgrade/lts/4.4.3.0/schema_update.sql"
}
```

## 工具调用 · `read`

调用 ID：`call_01_mdFKNEwKmlDGlzoBeao65265`

```text
{
  "file_path": "app/deliverable/core/src/dao/src/main/resources/sql/schema-entities.sql"
}
```

### 实际结果 · `read` · `call_00_ZX3ft5PfFncKAFPHLN4W7943`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/data/upgrade/lts/4.4.3.0/schema_update.sql</path>
<type>file</type>
<content>
1: --
2: -- SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
3: -- SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
4: -- SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
5: --
6: 
7: -- Sprint 3: retain two-bus factor snapshots and add immutable three-bus load snapshots.
8: -- Safe to rerun if a patch fails before its schema version is recorded.
9: ALTER TABLE simulation_history ADD COLUMN IF NOT EXISTS loads_json VARCHAR(512);
10: ALTER TABLE simulation_history ALTER COLUMN load_factor DROP NOT NULL;
11: ALTER TABLE simulation_history DROP CONSTRAINT IF EXISTS simulation_history_load_factor_check;
12: ALTER TABLE simulation_history DROP CONSTRAINT IF EXISTS simulation_history_case_input_check;
13: ALTER TABLE simulation_history ADD CONSTRAINT simulation_history_case_input_check CHECK (
14:     (case_id = 'two-bus-20kv-v1' AND load_factor IS NOT NULL AND load_factor >= 0.5 AND load_factor <= 1.5
15:      AND loads_json IS NULL) OR
16:     (case_id = 'three-bus-20kv-v1' AND load_factor IS NULL AND loads_json IS NOT NULL
17:      AND octet_length(loads_json) <= 512)
18: );

(End of file - total 18 lines)
</content>
```

### 实际结果 · `read` · `call_01_mdFKNEwKmlDGlzoBeao65265`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/dao/src/main/resources/sql/schema-entities.sql</path>
<type>file</type>
<content>
1: --
2: -- SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
3: -- SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
4: -- SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
5: --
6: 
7: -- Also copied by the upgrade scripts that reach this table; MigrationIntegrationTest keeps them in sync.
8: CREATE TABLE IF NOT EXISTS sc_cluster (
9:     cluster_id uuid NOT NULL,
10:     license_secret varchar,
11:     license_claim_token varchar,
12:     non_production_uptime_ms bigint NOT NULL DEFAULT 0,
13:     non_production_last_tick bigint,
14:     non_production_confirmed_ts bigint,
15:     CONSTRAINT sc_cluster_pkey PRIMARY KEY (cluster_id)
16: );
17: 
18: -- Backstop against two concurrent install jobs both minting an id: a unique index on a constant
19: -- expression allows at most one row in the table, no matter how many rows race to insert.
20: CREATE UNIQUE INDEX IF NOT EXISTS sc_cluster_single_row ON sc_cluster ((true));
21: 
22: CREATE TABLE IF NOT EXISTS sc_schema_settings
23: (
24:     schema_version bigint NOT NULL,
25:     product varchar(2) NOT NULL,
26:     CONSTRAINT sc_schema_settings_pkey PRIMARY KEY (schema_version)
27: );
28: 
29: CREATE TABLE IF NOT EXISTS admin_settings (
30:     id uuid NOT NULL CONSTRAINT admin_settings_pkey PRIMARY KEY,
31:     tenant_id uuid NOT NULL,
32:     created_time bigint NOT NULL,
33:     json_value varchar(10000000),
34:     key varchar(255)
35: );
36: 
37: CREATE TABLE IF NOT EXISTS alarm (
38:     id uuid NOT NULL CONSTRAINT alarm_pkey PRIMARY KEY,
39:     created_time bigint NOT NULL,
40:     ack_ts bigint,
41:     clear_ts bigint,
42:     additional_info varchar,
43:     end_ts bigint,
44:     originator_id uuid,
45:     originator_type integer,
46:     propagate boolean,
47:     severity varchar(255),
48:     start_ts bigint,
49:     assign_ts bigint DEFAULT 0,
50:     assignee_id uuid,
51:     tenant_id uuid,
52:     customer_id uuid,
53:     propagate_relation_types varchar,
54:     type varchar(255),
55:     propagate_to_owner boolean,
56:     propagate_to_owner_hierarchy boolean,
57:     propagate_to_tenant boolean,
58:     acknowledged boolean,
59:     cleared boolean
60: );
61: 
62: CREATE TABLE IF NOT EXISTS alarm_comment (
63:     id uuid NOT NULL,
64:     created_time bigint NOT NULL,
65:     alarm_id uuid NOT NULL,
66:     user_id uuid,
67:     type varchar(255) NOT NULL,
68:     comment varchar(10000)
69: ) PARTITION BY RANGE (created_time);
70: 
71: CREATE TABLE IF NOT EXISTS entity_alarm (
72:     tenant_id uuid NOT NULL,
73:     entity_type varchar(32),
74:     entity_id uuid NOT NULL,
75:     originator_id uuid,
76:     created_time bigint NOT NULL,
77:     alarm_type varchar(255) NOT NULL,
78:     customer_id uuid,
79:     alarm_id uuid,
80:     CONSTRAINT entity_alarm_pkey PRIMARY KEY (entity_id, alarm_id),
81:     CONSTRAINT fk_entity_alarm_id FOREIGN KEY (alarm_id) REFERENCES alarm(id) ON DELETE CASCADE
82: );
83: 
84: CREATE TABLE IF NOT EXISTS converter (
85:     id uuid NOT NULL CONSTRAINT converter_pkey PRIMARY KEY,
86:     created_time bigint NOT NULL,
87:     additional_info varchar,
88:     configuration varchar(10000000),
89:     debug_settings varchar(1024),
90:     name varchar(255),
91:     tenant_id uuid,
92:     type varchar(255),
93:     integration_type varchar(255),
94:     external_id uuid,
95:     is_edge_template boolean DEFAULT false,
96:     version BIGINT DEFAULT 1,
97:     converter_version INT DEFAULT 1,
98:     CONSTRAINT converter_external_id_unq_key UNIQUE (tenant_id, external_id)
99: );
100: 
101: CREATE TABLE IF NOT EXISTS integration (
102:     id uuid NOT NULL CONSTRAINT integration_pkey PRIMARY KEY,
103:     created_time bigint NOT NULL,
104:     additional_info varchar,
105:     configuration varchar(10000000),
106:     debug_settings varchar(1024),
107:     enabled boolean,
108:     is_remote boolean,
109:     allow_create_devices_or_assets boolean,
110:     name varchar(255),
111:     secret varchar(255),
112:     converter_id uuid not null,
113:     downlink_converter_id uuid,
114:     routing_key varchar(255),
115:     tenant_id uuid,
116:     type varchar(255),
117:     external_id uuid,
118:     is_edge_template boolean DEFAULT false,
119:     version BIGINT DEFAULT 1,
120:     CONSTRAINT integration_external_id_unq_key UNIQUE (tenant_id, external_id),
121:     CONSTRAINT fk_integration_converter FOREIGN KEY (converter_id) REFERENCES converter(id),
122:     CONSTRAINT fk_integration_downlink_converter FOREIGN KEY (downlink_converter_id) REFERENCES converter(id)
123: );
124: 
125: CREATE TABLE IF NOT EXISTS audit_log (
126:     id uuid NOT NULL,
127:     created_time bigint NOT NULL,
128:     tenant_id uuid,
129:     customer_id uuid,
130:     entity_id uuid,
131:     entity_type varchar(255),
132:     entity_name varchar(255),
133:     user_id uuid,
134:     user_name varchar(255),
135:     action_type varchar(255),
136:     action_data varchar(1000000),
137:     action_status varchar(255),
138:     action_failure_details varchar(1000000)
139: ) PARTITION BY RANGE (created_time);
140: 
141: CREATE SEQUENCE IF NOT EXISTS attribute_kv_version_seq cache 1;
142: 
143: CREATE TABLE IF NOT EXISTS attribute_kv (
144:   entity_id uuid,
145:   attribute_type int,
146:   attribute_key int,
147:   bool_v boolean,
148:   str_v varchar(10000000),
149:   long_v bigint,
150:   dbl_v double precision,
151:   json_v json,
152:   last_update_ts bigint,
153:   version bigint default 0,
154:   CONSTRAINT attribute_kv_pkey PRIMARY KEY (entity_id, attribute_type, attribute_key)
155: );
156: 
157: CREATE TABLE IF NOT EXISTS component_descriptor (
158:     id uuid NOT NULL CONSTRAINT component_descriptor_pkey PRIMARY KEY,
159:     created_time bigint NOT NULL,
160:     actions varchar(255),
161:     clazz varchar UNIQUE,
162:     configuration_descriptor varchar,
163:     configuration_version int DEFAULT 0,
164:     name varchar(255),
165:     scope varchar(255),
166:     type varchar(255),
167:     clustering_mode varchar(255),
168:     has_queue_name boolean DEFAULT false,
169:     has_secrets boolean DEFAULT false
170: );
171: 
172: CREATE TABLE IF NOT EXISTS customer (
173:     id uuid NOT NULL CONSTRAINT customer_pkey PRIMARY KEY,
174:     created_time bigint NOT NULL,
175:     additional_info varchar,
176:     address varchar,
177:     address2 varchar,
178:     city varchar(255),
179:     country varchar(255),
180:     email varchar(255),
181:     phone varchar(255),
182:     state varchar(255),
183:     tenant_id uuid,
184:     parent_customer_id uuid,
185:     title varchar(255),
186:     zip varchar(255),
187:     external_id uuid,
188:     is_public boolean,
189:     version BIGINT DEFAULT 1,
190:     custom_menu_id uuid,
191:     CONSTRAINT customer_title_unq_key UNIQUE (tenant_id, title),
192:     CONSTRAINT customer_external_id_unq_key UNIQUE (tenant_id, external_id)
193: );
194: 
195: CREATE TABLE IF NOT EXISTS dashboard (
196:     id uuid NOT NULL CONSTRAINT dashboard_pkey PRIMARY KEY,
197:     created_time bigint NOT NULL,
198:     configuration varchar,
199:     assigned_customers varchar(1000000),
200:     tenant_id uuid,
201:     customer_id uuid,
202:     title varchar(255),
203:     mobile_hide boolean DEFAULT false,
204:     mobile_order int,
205:     image varchar(1000000),
206:     external_id uuid,
207:     version BIGINT DEFAULT 1,
208:     CONSTRAINT dashboard_external_id_unq_key UNIQUE (tenant_id, external_id)
209: );
210: 
211: CREATE TABLE IF NOT EXISTS rule_chain (
212:     id uuid NOT NULL CONSTRAINT rule_chain_pkey PRIMARY KEY,
213:     created_time bigint NOT NULL,
214:     additional_info varchar,
215:     configuration varchar(10000000),
216:     notes varchar(1000000),
217:     name varchar(255),
218:     type varchar(255),
219:     first_rule_node_id uuid,
220:     root boolean,
221:     debug_mode boolean,
222:     tenant_id uuid,
223:     external_id uuid,
224:     version BIGINT DEFAULT 1,
225:     CONSTRAINT rule_chain_external_id_unq_key UNIQUE (tenant_id, external_id)
226: );
227: 
228: CREATE TABLE IF NOT EXISTS rule_node (
229:     id uuid NOT NULL CONSTRAINT rule_node_pkey PRIMARY KEY,
230:     created_time bigint NOT NULL,
231:     rule_chain_id uuid,
232:     additional_info varchar,
233:     configuration_version int DEFAULT 0,
234:     configuration varchar(10000000),
235:     type varchar(255),
236:     name varchar(255),
237:     debug_settings varchar(1024),
238:     singleton_mode boolean,
239:     queue_name varchar(255),
240:     external_id uuid
241: );
242: 
243: CREATE TABLE IF NOT EXISTS rule_node_state (
244:     id uuid NOT NULL CONSTRAINT rule_node_state_pkey PRIMARY KEY,
245:     created_time bigint NOT NULL,
246:     rule_node_id uuid NOT NULL,
247:     entity_type varchar(32) NOT NULL,
248:     entity_id uuid NOT NULL,
249:     state_data varchar(16384) NOT NULL,
250:     CONSTRAINT rule_node_state_unq_key UNIQUE (rule_node_id, entity_id),
251:     CONSTRAINT fk_rule_node_state_node_id FOREIGN KEY (rule_node_id) REFERENCES rule_node(id) ON DELETE CASCADE
252: );
253: 
254: CREATE TABLE IF NOT EXISTS ota_package (
255:     id uuid NOT NULL CONSTRAINT ota_package_pkey PRIMARY KEY,
256:     created_time bigint NOT NULL,
257:     tenant_id uuid NOT NULL,
258:     device_profile_id uuid ,
259:     type varchar(32) NOT NULL,
260:     title varchar(255) NOT NULL,
261:     version varchar(255) NOT NULL,
262:     tag varchar(255),
263:     url varchar(255),
264:     file_name varchar(255),
265:     content_type varchar(255),
266:     checksum_algorithm varchar(32),
267:     checksum varchar(1020),
268:     data oid,
269:     data_size bigint,
270:     additional_info varchar,
271:     external_id uuid,
272:     CONSTRAINT ota_package_tenant_title_version_unq_key UNIQUE (tenant_id, title, version),
273:     CONSTRAINT ota_package_external_id_unq_key UNIQUE (tenant_id, external_id)
274: );
275: 
276: CREATE TABLE IF NOT EXISTS queue (
277:     id uuid NOT NULL CONSTRAINT queue_pkey PRIMARY KEY,
278:     created_time bigint NOT NULL,
279:     tenant_id uuid,
280:     name varchar(255),
281:     topic varchar(255),
282:     poll_interval int,
283:     partitions int,
284:     consumer_per_partition boolean,
285:     pack_processing_timeout bigint,
286:     submit_strategy varchar(255),
287:     processing_strategy varchar(255),
288:     additional_info varchar
289: );
290: 
291: CREATE TABLE IF NOT EXISTS asset_profile (
292:     id uuid NOT NULL CONSTRAINT asset_profile_pkey PRIMARY KEY,
293:     created_time bigint NOT NULL,
294:     name varchar(255),
295:     image varchar(1000000),
296:     description varchar,
297:     is_default boolean,
298:     tenant_id uuid,
299:     default_rule_chain_id uuid,
300:     default_dashboard_id uuid,
301:     default_queue_name varchar(255),
302:     default_edge_rule_chain_id uuid,
303:     external_id uuid,
304:     version BIGINT DEFAULT 1,
305:     CONSTRAINT asset_profile_name_unq_key UNIQUE (tenant_id, name),
306:     CONSTRAINT asset_profile_external_id_unq_key UNIQUE (tenant_id, external_id),
307:     CONSTRAINT fk_default_rule_chain_asset_profile FOREIGN KEY (default_rule_chain_id) REFERENCES rule_chain(id),
308:     CONSTRAINT fk_default_dashboard_asset_profile FOREIGN KEY (default_dashboard_id) REFERENCES dashboard(id),
309:     CONSTRAINT fk_default_edge_rule_chain_asset_profile FOREIGN KEY (default_edge_rule_chain_id) REFERENCES rule_chain(id)
310: );
311: 
312: CREATE TABLE IF NOT EXISTS asset (
313:     id uuid NOT NULL CONSTRAINT asset_pkey PRIMARY KEY,
314:     created_time bigint NOT NULL,
315:     additional_info varchar,
316:     customer_id uuid,
317:     asset_profile_id uuid NOT NULL,
318:     name varchar(255),
319:     label varchar(255),
320:     tenant_id uuid,
321:     type varchar(255),
322:     external_id uuid,
323:     version BIGINT DEFAULT 1,
324:     CONSTRAINT asset_name_unq_key UNIQUE (tenant_id, name),
325:     CONSTRAINT asset_external_id_unq_key UNIQUE (tenant_id, external_id),
326:     CONSTRAINT fk_asset_profile FOREIGN KEY (asset_profile_id) REFERENCES asset_profile(id)
327: );
328: 
329: CREATE TABLE IF NOT EXISTS device_profile (
330:     id uuid NOT NULL CONSTRAINT device_profile_pkey PRIMARY KEY,
331:     created_time bigint NOT NULL,
332:     name varchar(255),
333:     type varchar(255),
334:     image varchar(1000000),
335:     transport_type varchar(255),
336:     provision_type varchar(255),
337:     profile_data jsonb,
338:     description varchar,
339:     is_default boolean,
340:     tenant_id uuid,
341:     firmware_id uuid,
342:     software_id uuid,
343:     default_rule_chain_id uuid,
344:     default_dashboard_id uuid,
345:     default_queue_name varchar(255),
346:     provision_device_key varchar,
347:     default_edge_rule_chain_id uuid,
348:     external_id uuid,
349:     version BIGINT DEFAULT 1,
350:     CONSTRAINT device_profile_name_unq_key UNIQUE (tenant_id, name),
351:     CONSTRAINT device_provision_key_unq_key UNIQUE (provision_device_key),
352:     CONSTRAINT device_profile_external_id_unq_key UNIQUE (tenant_id, external_id),
353:     CONSTRAINT fk_default_rule_chain_device_profile FOREIGN KEY (default_rule_chain_id) REFERENCES rule_chain(id),
354:     CONSTRAINT fk_default_dashboard_device_profile FOREIGN KEY (default_dashboard_id) REFERENCES dashboard(id),
355:     CONSTRAINT fk_firmware_device_profile FOREIGN KEY (firmware_id) REFERENCES ota_package(id),
356:     CONSTRAINT fk_software_device_profile FOREIGN KEY (software_id) REFERENCES ota_package(id),
357:     CONSTRAINT fk_default_edge_rule_chain_device_profile FOREIGN KEY (default_edge_rule_chain_id) REFERENCES rule_chain(id)
358: );
359: 
360: DO
361: $$
362:     BEGIN
363:         IF NOT EXISTS(SELECT 1 FROM pg_constraint WHERE conname = 'fk_device_profile_ota_package') THEN
364:             ALTER TABLE ota_package
365:                 ADD CONSTRAINT fk_device_profile_ota_package
366:                     FOREIGN KEY (device_profile_id) REFERENCES device_profile (id)
367:                         ON DELETE CASCADE;
368:         END IF;
369:     END;
370: $$;
371: 
372: -- We will use one-to-many relation in the first release and extend this feature in case of user requests
373: -- CREATE TABLE IF NOT EXISTS device_profile_firmware (
374: --     device_profile_id uuid NOT NULL,
375: --     firmware_id uuid NOT NULL,
376: --     CONSTRAINT device_profile_firmware_unq_key UNIQUE (device_profile_id, firmware_id),
377: --     CONSTRAINT fk_device_profile_firmware_device_profile FOREIGN KEY (device_profile_id) REFERENCES device_profile(id) ON DELETE CASCADE,
378: --     CONSTRAINT fk_device_profile_firmware_firmware FOREIGN KEY (firmware_id) REFERENCES firmware(id) ON DELETE CASCADE,
379: -- );
380: 
381: CREATE TABLE IF NOT EXISTS device (
382:     id uuid NOT NULL CONSTRAINT device_pkey PRIMARY KEY,
383:     created_time bigint NOT NULL,
384:     additional_info varchar,
385:     customer_id uuid,
386:     device_profile_id uuid NOT NULL,
387:     device_data jsonb,
388:     type varchar(255),
389:     name varchar(255),
390:     label varchar(255),
391:     tenant_id uuid,
392:     firmware_id uuid,
393:     software_id uuid,
394:     external_id uuid,
395:     version BIGINT DEFAULT 1,
396:     CONSTRAINT device_name_unq_key UNIQUE (tenant_id, name),
397:     CONSTRAINT device_external_id_unq_key UNIQUE (tenant_id, external_id),
398:     CONSTRAINT fk_device_profile FOREIGN KEY (device_profile_id) REFERENCES device_profile(id),
399:     CONSTRAINT fk_firmware_device FOREIGN KEY (firmware_id) REFERENCES ota_package(id),
400:     CONSTRAINT fk_software_device FOREIGN KEY (software_id) REFERENCES ota_package(id)
401: );
402: 
403: CREATE TABLE IF NOT EXISTS device_credentials (
404:     id uuid NOT NULL CONSTRAINT device_credentials_pkey PRIMARY KEY,
405:     created_time bigint NOT NULL,
406:     credentials_id varchar,
407:     credentials_type varchar(255),
408:     credentials_value varchar,
409:     device_id uuid,
410:     version BIGINT DEFAULT 1,
411:     CONSTRAINT device_credentials_id_unq_key UNIQUE (credentials_id),
412:     CONSTRAINT device_credentials_device_id_unq_key UNIQUE (device_id)
413: );
414: 
415: CREATE TABLE IF NOT EXISTS rule_node_debug_event (
416:     id uuid NOT NULL,
417:     tenant_id uuid NOT NULL ,
418:     ts bigint NOT NULL,
419:     entity_id uuid NOT NULL,
420:     service_id varchar,
421:     e_type varchar,
422:     e_entity_id uuid,
423:     e_entity_type varchar,
424:     e_msg_id uuid,
425:     e_msg_type varchar,
426:     e_data_type varchar,
427:     e_relation_type varchar,
428:     e_data varchar,
429:     e_metadata varchar,
430:     e_error varchar
431: ) PARTITION BY RANGE (ts);
432: 
433: CREATE TABLE IF NOT EXISTS rule_chain_debug_event (
434:     id uuid NOT NULL,
435:     tenant_id uuid NOT NULL,
436:     ts bigint NOT NULL,
437:     entity_id uuid NOT NULL,
438:     service_id varchar NOT NULL,
439:     e_message varchar,
440:     e_error varchar
441: ) PARTITION BY RANGE (ts);
442: 
443: CREATE TABLE IF NOT EXISTS converter_debug_event (
444:     id uuid NOT NULL,
445:     tenant_id uuid NOT NULL,
446:     ts bigint NOT NULL,
447:     entity_id uuid NOT NULL,
448:     service_id varchar NOT NULL,
449:     e_type varchar,
450:     e_in_message_type varchar,
451:     e_in_message varchar,
452:     e_out_message_type varchar,
453:     e_out_message varchar,
454:     e_metadata varchar,
455:     e_error varchar
456: ) PARTITION BY RANGE (ts);
457: 
458: CREATE TABLE IF NOT EXISTS integration_debug_event (
459:     id uuid NOT NULL,
460:     tenant_id uuid NOT NULL,
461:     ts bigint NOT NULL,
462:     entity_id uuid NOT NULL,
463:     service_id varchar NOT NULL,
464:     e_type varchar,
465:     e_message_type varchar,
466:     e_message varchar,
467:     e_status varchar,
468:     e_error varchar
469: ) PARTITION BY RANGE (ts);
470: 
471: CREATE TABLE IF NOT EXISTS raw_data_event (
472:     id uuid NOT NULL,
473:     tenant_id uuid NOT NULL,
474:     ts bigint NOT NULL,
475:     entity_id uuid NOT NULL,
476:     service_id varchar NOT NULL,
477:     e_uuid varchar,
478:     e_message_type varchar,
479:     e_message varchar
480: ) PARTITION BY RANGE (ts);
481: 
482: CREATE TABLE IF NOT EXISTS stats_event (
483:     id uuid NOT NULL,
484:     tenant_id uuid NOT NULL,
485:     ts bigint NOT NULL,
486:     entity_id uuid NOT NULL,
487:     service_id varchar NOT NULL,
488:     e_messages_processed bigint NOT NULL,
489:     e_errors_occurred bigint NOT NULL
490: ) PARTITION BY RANGE (ts);
491: 
492: CREATE TABLE IF NOT EXISTS lc_event (
493:     id uuid NOT NULL,
494:     tenant_id uuid NOT NULL,
495:     ts bigint NOT NULL,
496:     entity_id uuid NOT NULL,
497:     service_id varchar NOT NULL,
498:     e_type varchar NOT NULL,
499:     e_success boolean NOT NULL,
500:     e_error varchar
501: ) PARTITION BY RANGE (ts);
502: 
503: CREATE TABLE IF NOT EXISTS error_event (
504:     id uuid NOT NULL,
505:     tenant_id uuid NOT NULL,
506:     ts bigint NOT NULL,
507:     entity_id uuid NOT NULL,
508:     service_id varchar NOT NULL,
509:     e_method varchar NOT NULL,
510:     e_error varchar
511: ) PARTITION BY RANGE (ts);
512: 
513: CREATE SEQUENCE IF NOT EXISTS relation_version_seq cache 1;
514: 
515: CREATE TABLE IF NOT EXISTS relation (
516:     from_id uuid,
517:     from_type varchar(255),
518:     to_id uuid,
519:     to_type varchar(255),
520:     relation_type_group varchar(255),
521:     relation_type varchar(255),
522:     additional_info varchar,
523:     version bigint default 0,
524:     CONSTRAINT relation_pkey PRIMARY KEY (from_id, from_type, relation_type_group, relation_type, to_id, to_type)
525: );
526: 
527: CREATE TABLE IF NOT EXISTS sc_user (
528:     id uuid NOT NULL CONSTRAINT sc_user_pkey PRIMARY KEY,
529:     created_time bigint NOT NULL,
530:     additional_info varchar,
531:     authority varchar(255),
532:     customer_id uuid,
533:     email varchar(255) UNIQUE,
534:     first_name varchar(255),
535:     last_name varchar(255),
536:     phone varchar(255),
537:     tenant_id uuid,
538:     version BIGINT DEFAULT 1,
539:     custom_menu_id uuid,
540:     external_id uuid,
541:     CONSTRAINT sc_user_external_id_unq_key UNIQUE (tenant_id, external_id)
542: );
543: 
544: CREATE TABLE IF NOT EXISTS tenant_profile (
545:     id uuid NOT NULL CONSTRAINT tenant_profile_pkey PRIMARY KEY,
546:     created_time bigint NOT NULL,
547:     name varchar(255),
548:     profile_data jsonb,
549:     description varchar,
550:     is_default boolean,
551:     isolated_tb_core boolean,
552:     isolated_tb_rule_engine boolean,
553:     CONSTRAINT tenant_profile_name_unq_key UNIQUE (name)
554: );
555: 
556: CREATE TABLE IF NOT EXISTS tenant (
557:     id uuid NOT NULL CONSTRAINT tenant_pkey PRIMARY KEY,
558:     created_time bigint NOT NULL,
559:     additional_info varchar,
560:     tenant_profile_id uuid NOT NULL,
561:     address varchar,
562:     address2 varchar,
563:     city varchar(255),
564:     country varchar(255),
565:     email varchar(255),
566:     phone varchar(255),
567:     region varchar(255),
568:     state varchar(255),
569:     title varchar(255),
570:     zip varchar(255),
571:     version BIGINT DEFAULT 1,
572:     CONSTRAINT fk_tenant_profile FOREIGN KEY (tenant_profile_id) REFERENCES tenant_profile(id)
573: );
574: 
575: CREATE TABLE IF NOT EXISTS user_credentials (
576:     id uuid NOT NULL CONSTRAINT user_credentials_pkey PRIMARY KEY,
577:     created_time bigint NOT NULL,
578:     activate_token varchar(255) UNIQUE,
579:     activate_token_exp_time BIGINT,
580:     enabled boolean,
581:     password varchar(255),
582:     reset_token varchar(255) UNIQUE,
583:     reset_token_exp_time BIGINT,
584:     user_id uuid UNIQUE,
585:     additional_info varchar DEFAULT '{}',
586:     last_login_ts BIGINT,
587:     failed_login_attempts INT
588: );
589: 
590: CREATE TABLE IF NOT EXISTS widget_type (
591:     id uuid NOT NULL CONSTRAINT widget_type_pkey PRIMARY KEY,
592:     created_time bigint NOT NULL,
593:     fqn varchar(512),
594:     descriptor varchar(1000000),
595:     name varchar(255),
596:     tenant_id uuid,
597:     image varchar(1000000),
598:     scada boolean NOT NULL DEFAULT false,
599:     deprecated boolean NOT NULL DEFAULT false,
600:     description varchar(1024),
601:     tags text[],
602:     external_id uuid,
603:     version BIGINT DEFAULT 1,
604:     CONSTRAINT uq_widget_type_fqn UNIQUE (tenant_id, fqn),
605:     CONSTRAINT widget_type_external_id_unq_key UNIQUE (tenant_id, external_id)
606: );
607: 
608: CREATE TABLE IF NOT EXISTS widgets_bundle (
609:     id uuid NOT NULL CONSTRAINT widgets_bundle_pkey PRIMARY KEY,
610:     created_time bigint NOT NULL,
611:     alias varchar(255),
612:     tenant_id uuid,
613:     title varchar(255),
614:     image varchar(1000000),
615:     scada boolean NOT NULL DEFAULT false,
616:     description varchar(1024),
617:     widgets_bundle_order int,
618:     external_id uuid,
619:     version BIGINT DEFAULT 1,
620:     CONSTRAINT uq_widgets_bundle_alias UNIQUE (tenant_id, alias),
621:     CONSTRAINT widgets_bundle_external_id_unq_key UNIQUE (tenant_id, external_id)
622: );
623: 
624: CREATE TABLE IF NOT EXISTS widgets_bundle_widget (
625:     widgets_bundle_id uuid NOT NULL,
626:     widget_type_id uuid NOT NULL,
627:     widget_type_order int NOT NULL DEFAULT 0,
628:     CONSTRAINT widgets_bundle_widget_pkey PRIMARY KEY (widgets_bundle_id, widget_type_id),
629:     CONSTRAINT fk_widgets_bundle FOREIGN KEY (widgets_bundle_id) REFERENCES widgets_bundle(id) ON DELETE CASCADE,
630:     CONSTRAINT fk_widget_type FOREIGN KEY (widget_type_id) REFERENCES widget_type(id) ON DELETE CASCADE
631: );
632: 
633: CREATE TABLE IF NOT EXISTS entity_group (
634:     id uuid NOT NULL CONSTRAINT entity_group_pkey PRIMARY KEY,
635:     created_time bigint NOT NULL,
636:     type varchar(255) NOT NULL,
637:     name varchar(255),
638:     owner_id uuid,
639:     owner_type varchar(255),
640:     additional_info varchar,
641:     configuration varchar(10000000),
642:     external_id uuid,
643:     version BIGINT DEFAULT 1,
644:     CONSTRAINT group_name_per_owner_unq_key UNIQUE (owner_id, owner_type, type, name)
645: );
646: 
647: CREATE TABLE IF NOT EXISTS scheduler_event (
648:     id uuid NOT NULL CONSTRAINT scheduler_event_pkey PRIMARY KEY,
649:     created_time bigint NOT NULL,
650:     additional_info varchar,
651:     customer_id uuid,
652:     originator_id uuid,
653:     originator_type varchar(255),
654:     name varchar(255),
655:     tenant_id uuid,
656:     type varchar(255),
657:     schedule varchar,
658:     configuration varchar(10000000),
659:     enabled boolean,
660:     external_id uuid,
661:     version BIGINT DEFAULT 1,
662:     CONSTRAINT scheduler_event_external_id_unq_key UNIQUE (tenant_id, external_id)
663: );
664: 
665: CREATE TABLE IF NOT EXISTS secret (
666:     id uuid NOT NULL CONSTRAINT secret_pkey PRIMARY KEY,
667:     created_time bigint NOT NULL,
668:     tenant_id uuid,
669:     name varchar(255),
670:     type varchar(255),
671:     description varchar(255),
672:     value bytea,
673:     CONSTRAINT secret_unq_key UNIQUE (tenant_id, name)
674: );
675: 
676: CREATE TABLE IF NOT EXISTS encryption_key (
677:     id uuid NOT NULL CONSTRAINT encryption_key_pkey PRIMARY KEY,
678:     created_time bigint NOT NULL,
679:     tenant_id uuid,
680:     password varchar(255),
681:     salt varchar(255)
682: );
683: 
684: CREATE TABLE IF NOT EXISTS blob_entity (
685:     id uuid NOT NULL,
686:     created_time bigint NOT NULL,
687:     tenant_id uuid,
688:     customer_id uuid,
689:     name varchar(255),
690:     type varchar(255),
691:     content_type varchar(255),
692:     data varchar(10485760),
693:     additional_info varchar
694: ) PARTITION BY RANGE (created_time);
695: 
696: CREATE TABLE IF NOT EXISTS entity_view (
697:     id uuid NOT NULL CONSTRAINT entity_view_pkey PRIMARY KEY,
698:     created_time bigint NOT NULL,
699:     entity_id uuid,
700:     entity_type varchar(255),
701:     tenant_id uuid,
702:     customer_id uuid,
703:     type varchar(255),
704:     name varchar(255),
705:     keys varchar(10000000),
706:     start_ts bigint,
707:     end_ts bigint,
708:     additional_info varchar,
709:     external_id uuid,
710:     version BIGINT DEFAULT 1,
711:     CONSTRAINT entity_view_external_id_unq_key UNIQUE (tenant_id, external_id)
712: );
713: 
714: CREATE TABLE IF NOT EXISTS role (
715:     id uuid NOT NULL CONSTRAINT role_pkey PRIMARY KEY,
716:     created_time bigint NOT NULL,
717:     tenant_id uuid,
718:     customer_id uuid,
719:     name varchar(255),
720:     type varchar(255),
721:     permissions varchar(10000000),
722:     excluded_permissions varchar(1000000),
723:     additional_info varchar,
724:     external_id uuid,
725:     version BIGINT DEFAULT 1,
726:     CONSTRAINT role_external_id_unq_key UNIQUE (tenant_id, external_id)
727: );
728: 
729: CREATE TABLE IF NOT EXISTS group_permission (
730:     id uuid NOT NULL CONSTRAINT group_permission_pkey PRIMARY KEY,
731:     created_time bigint NOT NULL,
732:     tenant_id uuid,
733:     role_id uuid,
734:     user_group_id uuid,
735:     entity_group_id uuid,
736:     entity_group_type varchar(255),
737:     is_public boolean
738: );
739: 
740: CREATE SEQUENCE IF NOT EXISTS ts_kv_latest_version_seq cache 1;
741: 
742: CREATE TABLE IF NOT EXISTS ts_kv_latest
743: (
744:     entity_id uuid   NOT NULL,
745:     key       int    NOT NULL,
746:     ts        bigint NOT NULL,
747:     bool_v    boolean,
748:     str_v     varchar(10000000),
749:     long_v    bigint,
750:     dbl_v     double precision,
751:     json_v    json,
752:     version bigint default 0,
753:     CONSTRAINT ts_kv_latest_pkey PRIMARY KEY (entity_id, key)
754: );
755: 
756: CREATE TABLE IF NOT EXISTS key_dictionary
757: (
758:     key    varchar(255) NOT NULL,
759:     key_id serial UNIQUE,
760:     CONSTRAINT key_dictionary_id_pkey PRIMARY KEY (key)
761: );
762: 
763: CREATE TABLE IF NOT EXISTS oauth2_client (
764:     id uuid NOT NULL CONSTRAINT oauth2_client_pkey PRIMARY KEY,
765:     created_time bigint NOT NULL,
766:     tenant_id uuid NOT NULL,
767:     customer_id uuid NOT NULL default '13814000-1dd2-11b2-8080-808080808080',
768:     title varchar(100) NOT NULL,
769:     additional_info varchar,
770:     client_id varchar(255),
771:     client_secret varchar(2048),
772:     authorization_uri varchar(255),
773:     token_uri varchar(255),
774:     scope varchar(255),
775:     platforms varchar(255),
776:     user_info_uri varchar(255),
777:     user_name_attribute_name varchar(255),
778:     jwk_set_uri varchar(255),
779:     client_authentication_method varchar(255),
780:     login_button_label varchar(255),
781:     login_button_icon varchar(255),
782:     allow_user_creation boolean,
783:     activate_user boolean,
784:     type varchar(31),
785:     basic_email_attribute_key varchar(31),
786:     basic_first_name_attribute_key varchar(31),
787:     basic_last_name_attribute_key varchar(31),
788:     basic_tenant_name_strategy varchar(31),
789:     basic_tenant_name_pattern varchar(255),
790:     basic_customer_name_pattern varchar(255),
791:     basic_default_dashboard_name varchar(255),
792:     basic_always_full_screen boolean,
793:     basic_parent_customer_name_pattern varchar(255),
794:     basic_user_groups_name_pattern varchar(1024),
795:     custom_url varchar(255),
796:     custom_username varchar(255),
797:     custom_password varchar(255),
798:     custom_send_token boolean
799: );
800: 
801: CREATE TABLE IF NOT EXISTS domain (
802:     id uuid NOT NULL CONSTRAINT domain_pkey PRIMARY KEY,
803:     created_time bigint NOT NULL,
804:     tenant_id uuid NOT NULL,
805:     customer_id uuid NOT NULL default '13814000-1dd2-11b2-8080-808080808080',
806:     name varchar(255) UNIQUE,
807:     oauth2_enabled boolean,
808:     edge_enabled boolean
809: );
810: 
811: CREATE TABLE IF NOT EXISTS mobile_app (
812:     id uuid NOT NULL CONSTRAINT mobile_app_pkey PRIMARY KEY,
813:     created_time bigint NOT NULL,
814:     tenant_id uuid,
815:     pkg_name varchar(255),
816:     title varchar(255),
817:     app_secret varchar(2048),
818:     platform_type varchar(32),
819:     status varchar(32),
820:     version_info varchar(100000),
821:     store_info varchar(16384),
822:     CONSTRAINT mobile_app_pkg_name_platform_unq_key UNIQUE (pkg_name, platform_type)
823: );
824: 
825: CREATE TABLE IF NOT EXISTS mobile_app_bundle (
826:     id uuid NOT NULL CONSTRAINT mobile_app_bundle_pkey PRIMARY KEY,
827:     created_time bigint NOT NULL,
828:     tenant_id uuid,
829:     title varchar(255),
830:     description varchar(1024),
831:     android_app_id uuid UNIQUE,
832:     ios_app_id uuid UNIQUE,
833:     layout_config varchar(16384),
834:     self_registration_config varchar(16384),
835:     terms_of_use varchar(10000000),
836:     privacy_policy varchar(10000000),
837:     oauth2_enabled boolean,
838:     CONSTRAINT fk_android_app_id FOREIGN KEY (android_app_id) REFERENCES mobile_app(id) ON DELETE SET NULL,
839:     CONSTRAINT fk_ios_app_id FOREIGN KEY (ios_app_id) REFERENCES mobile_app(id) ON DELETE SET NULL
840: );
841: 
842: CREATE TABLE IF NOT EXISTS domain_oauth2_client (
843:     domain_id uuid NOT NULL,
844:     oauth2_client_id uuid NOT NULL,
845:     CONSTRAINT fk_domain FOREIGN KEY (domain_id) REFERENCES domain(id) ON DELETE CASCADE,
846:     CONSTRAINT fk_oauth2_client FOREIGN KEY (oauth2_client_id) REFERENCES oauth2_client(id) ON DELETE CASCADE
847: );
848: 
849: CREATE TABLE IF NOT EXISTS mobile_app_bundle_oauth2_client (
850:     mobile_app_bundle_id uuid NOT NULL,
851:     oauth2_client_id uuid NOT NULL,
852:     CONSTRAINT fk_domain FOREIGN KEY (mobile_app_bundle_id) REFERENCES mobile_app_bundle(id) ON DELETE CASCADE,
853:     CONSTRAINT fk_oauth2_client FOREIGN KEY (oauth2_client_id) REFERENCES oauth2_client(id) ON DELETE CASCADE
854: );
855: 
856: CREATE TABLE IF NOT EXISTS oauth2_client_registration_template (
857:     id uuid NOT NULL CONSTRAINT oauth2_client_registration_template_pkey PRIMARY KEY,
858:     created_time bigint NOT NULL,
859:     additional_info varchar,
860:     provider_id varchar(255),
861:     authorization_uri varchar(255),
862:     token_uri varchar(255),
863:     scope varchar(255),
864:     user_info_uri varchar(255),
865:     user_name_attribute_name varchar(255),
866:     jwk_set_uri varchar(255),
867:     client_authentication_method varchar(255),
868:     type varchar(31),
869:     basic_email_attribute_key varchar(31),
870:     basic_first_name_attribute_key varchar(31),
871:     basic_last_name_attribute_key varchar(31),
872:     basic_tenant_name_strategy varchar(31),
873:     basic_tenant_name_pattern varchar(255),
874:     basic_customer_name_pattern varchar(255),
875:     basic_default_dashboard_name varchar(255),
876:     basic_always_full_screen boolean,
877:     basic_parent_customer_name_pattern varchar(255),
878:     basic_user_groups_name_pattern varchar(1024),
879:     comment varchar,
880:     login_button_icon varchar(255),
881:     login_button_label varchar(255),
882:     help_link varchar(255),
883:     CONSTRAINT oauth2_template_provider_id_unq_key UNIQUE (provider_id)
884: );
885: 
886: CREATE TABLE IF NOT EXISTS api_usage_state (
887:     id uuid NOT NULL CONSTRAINT usage_record_pkey PRIMARY KEY,
888:     created_time bigint NOT NULL,
889:     tenant_id uuid,
890:     entity_type varchar(32),
891:     entity_id uuid,
892:     transport varchar(32),
893:     db_storage varchar(32),
894:     re_exec varchar(32),
895:     js_exec varchar(32),
896:     sc_expression_exec varchar(32),
897:     email_exec varchar(32),
898:     sms_exec varchar(32),
899:     alarm_exec varchar(32),
900:     report_exec varchar(32),
901:     ai varchar(32),
902:     version BIGINT DEFAULT 1,
903:     CONSTRAINT api_usage_state_unq_key UNIQUE (tenant_id, entity_id)
904: );
905: 
906: CREATE TABLE IF NOT EXISTS api_key (
907:     id uuid NOT NULL CONSTRAINT api_key_pkey PRIMARY KEY,
908:     created_time bigint NOT NULL,
909:     tenant_id uuid,
910:     user_id uuid,
911:     value varchar(512),
912:     enabled boolean NOT NULL DEFAULT TRUE,
913:     expiration_time bigint DEFAULT 0,
914:     description varchar(255),
915:     internal boolean NOT NULL DEFAULT FALSE,
916:     permissions json,
917:     CONSTRAINT api_key_value_unq_key UNIQUE (value)
918: );
919: 
920: CREATE TABLE IF NOT EXISTS resource (
921:     id uuid NOT NULL CONSTRAINT resource_pkey PRIMARY KEY,
922:     created_time bigint NOT NULL,
923:     tenant_id uuid NOT NULL,
924:     customer_id uuid,
925:     title varchar(255) NOT NULL,
926:     resource_type varchar(32) NOT NULL,
927:     resource_sub_type varchar(32),
928:     resource_key varchar(255) NOT NULL,
929:     search_text varchar(255),
930:     file_name varchar(255) NOT NULL,
931:     data bytea,
932:     etag varchar,
933:     descriptor varchar,
934:     preview bytea,
935:     is_public boolean default true,
936:     public_resource_key varchar(32) unique,
937:     external_id uuid,
938:     CONSTRAINT resource_unq_key UNIQUE (tenant_id, resource_type, resource_key)
939: );
940: 
941: CREATE TABLE IF NOT EXISTS edge (
942:     id uuid NOT NULL CONSTRAINT edge_pkey PRIMARY KEY,
943:     created_time bigint NOT NULL,
944:     additional_info varchar,
945:     customer_id uuid,
946:     root_rule_chain_id uuid,
947:     type varchar(255),
948:     name varchar(255),
949:     label varchar(255),
950:     routing_key varchar(255),
951:     secret varchar(255),
952:     edge_license_key varchar,
953:     cloud_endpoint varchar(255),
954:     tenant_id uuid,
955:     version BIGINT DEFAULT 1,
956:     CONSTRAINT edge_name_unq_key UNIQUE (tenant_id, name),
957:     CONSTRAINT edge_routing_key_unq_key UNIQUE (routing_key)
958: );
959: 
960: CREATE TABLE IF NOT EXISTS agent_profile (
961:     id uuid NOT NULL CONSTRAINT agent_profile_pkey PRIMARY KEY,
962:     created_time bigint NOT NULL,
963:     tenant_id uuid NOT NULL,
964:     name varchar(255) NOT NULL,
965:     description varchar(255),
966:     provision_key varchar(255),
967:     provision_secret varchar(255),
968:     provision_type varchar(32) NOT NULL DEFAULT 'AUTO_INSTALL_PER_APP_TYPE',
969:     is_default boolean NOT NULL DEFAULT false,
970:     version BIGINT DEFAULT 1,
971:     CONSTRAINT agent_profile_name_unq_key UNIQUE (tenant_id, name),
972:     CONSTRAINT agent_profile_provision_key_unq_key UNIQUE (provision_key)
973: );
974: 
975: CREATE TABLE IF NOT EXISTS agent (
976:     id uuid NOT NULL CONSTRAINT agent_pkey PRIMARY KEY,
977:     created_time bigint NOT NULL,
978:     customer_id uuid,
979:     name varchar(255),
980:     description varchar(255),
981:     routing_key varchar(255),
982:     secret varchar(255),
983:     tenant_id uuid NOT NULL,
984:     agent_profile_id uuid NOT NULL,
985:     additional_info varchar,
986:     version BIGINT DEFAULT 1,
987:     CONSTRAINT agent_name_unq_key UNIQUE (tenant_id, name),
988:     CONSTRAINT agent_routing_key_unq_key UNIQUE (routing_key),
989:     CONSTRAINT fk_agent_agent_profile FOREIGN KEY (agent_profile_id) REFERENCES agent_profile(id)
990: );
991: 
992: CREATE TABLE IF NOT EXISTS agent_app_profile (
993:     id uuid NOT NULL CONSTRAINT agent_app_profile_pkey PRIMARY KEY,
994:     created_time bigint NOT NULL,
995:     tenant_id uuid NOT NULL,
996:     name varchar(255) NOT NULL,
997:     description varchar(255),
998:     app_type varchar(32) NOT NULL,
999:     template_version varchar(255) NOT NULL,
1000:     config varchar(10000000),
1001:     version BIGINT DEFAULT 1,
1002:     CONSTRAINT agent_app_profile_name_unq_key UNIQUE (tenant_id, name)
1003: );
1004: 
1005: CREATE TABLE IF NOT EXISTS agent_application (
1006:     id uuid NOT NULL CONSTRAINT agent_application_pkey PRIMARY KEY,
1007:     created_time bigint NOT NULL,
1008:     tenant_id uuid NOT NULL,
1009:     agent_id uuid NOT NULL,
1010:     app_type varchar(32) NOT NULL,
1011:     name varchar(255),
1012:     template_version varchar(255),
1013:     desired_template_version varchar(255),
1014:     config varchar(10000000),
1015:     project_name varchar(255),
1016:     pending_deletion boolean NOT NULL DEFAULT false,
1017:     origin varchar(32),
1018:     application_profile_id uuid,
1019:     profile_config_version BIGINT,
1020:     version BIGINT DEFAULT 1,
1021:     CONSTRAINT agent_application_project_name_unq_key UNIQUE (agent_id, project_name),
1022:     CONSTRAINT fk_agent_application_agent FOREIGN KEY (agent_id) REFERENCES agent(id) ON DELETE CASCADE,
1023:     CONSTRAINT fk_agent_app_profile FOREIGN KEY (application_profile_id) REFERENCES agent_app_profile(id)
1024: );
1025: 
1026: CREATE TABLE IF NOT EXISTS agent_bulk_action (
1027:     id uuid NOT NULL CONSTRAINT agent_bulk_action_pkey PRIMARY KEY,
1028:     created_time bigint NOT NULL,
1029:     tenant_id uuid NOT NULL,
1030:     agent_profile_id uuid,
1031:     application_profile_id uuid,
1032:     action_type varchar(32) NOT NULL,
1033:     status varchar(32) NOT NULL DEFAULT 'QUEUED',
1034:     error_msg varchar(1024),
1035:     processing_started_time bigint,
1036:     total int NOT NULL DEFAULT 0,
1037:     submitted int NOT NULL DEFAULT 0,
1038:     skip_counts jsonb,
1039:     CONSTRAINT fk_agent_bulk_action_agent_profile FOREIGN KEY (agent_profile_id) REFERENCES agent_profile(id) ON DELETE CASCADE,
1040:     CONSTRAINT fk_agent_bulk_action_application_profile FOREIGN KEY (application_profile_id) REFERENCES agent_app_profile(id) ON DELETE CASCADE
1041: );
1042: 
1043: CREATE TABLE IF NOT EXISTS agent_app_event (
1044:     id uuid NOT NULL CONSTRAINT agent_app_event_pkey PRIMARY KEY,
1045:     created_time bigint NOT NULL,
1046:     tenant_id uuid NOT NULL,
1047:     application_id uuid,
1048:     agent_id uuid,
1049:     application_name varchar(255),
1050:     action_type varchar(32) NOT NULL,
1051:     agent_scoped boolean NOT NULL DEFAULT false,
1052:     start_status varchar(32) NOT NULL DEFAULT 'PENDING',
1053:     processing_status varchar(32),
1054:     current_step_id uuid,
1055:     current_activity varchar,
1056:     error_message varchar,
1057:     updated_time bigint NOT NULL,
1058:     step_states jsonb,
1059:     bulk_action_id uuid,
1060:     resolved_arguments jsonb,
1061:     winner_container_id varchar(64),
1062:     finalize_deadline_ts bigint,
1063:     context_metadata jsonb,
1064:     CONSTRAINT fk_agent_app_event_application FOREIGN KEY (application_id) REFERENCES agent_application(id) ON DELETE SET NULL,
1065:     CONSTRAINT fk_agent_app_event_bulk_action FOREIGN KEY (bulk_action_id) REFERENCES agent_bulk_action(id) ON DELETE SET NULL
1066: );
1067: 
1068: CREATE TABLE IF NOT EXISTS agent_app_unit (
1069:     id uuid NOT NULL CONSTRAINT agent_app_unit_pkey PRIMARY KEY,
1070:     created_time bigint NOT NULL,
1071:     tenant_id uuid NOT NULL,
1072:     agent_application_id uuid NOT NULL,
1073:     identifier varchar(255) NOT NULL,
1074:     type varchar(255) NOT NULL,
1075:     CONSTRAINT fk_agent_app_unit_agent_application FOREIGN KEY (agent_application_id) REFERENCES agent_application(id) ON DELETE CASCADE,
1076:     CONSTRAINT uq_agent_app_unit_app_id_identifier_type UNIQUE (agent_application_id, identifier, type)
1077: );
1078: 
1079: CREATE TABLE IF NOT EXISTS edge_event (
1080:     seq_id INT GENERATED ALWAYS AS IDENTITY,
1081:     id uuid NOT NULL,
1082:     created_time bigint NOT NULL,
1083:     edge_id uuid,
1084:     edge_event_type varchar(255),
1085:     edge_event_uid varchar(255),
1086:     entity_id uuid,
1087:     edge_event_action varchar(255),
1088:     body varchar(10000000),
1089:     tenant_id uuid,
1090:     entity_group_id uuid,
1091:     ts bigint NOT NULL
1092: ) PARTITION BY RANGE(created_time);
1093: ALTER TABLE IF EXISTS edge_event ALTER COLUMN seq_id SET CYCLE;
1094: 
1095: CREATE TABLE IF NOT EXISTS device_group_ota_package (
1096:     id uuid NOT NULL CONSTRAINT entity_group_firmware_pkey PRIMARY KEY,
1097:     group_id uuid NOT NULL,
1098:     ota_package_type varchar(32) NOT NULL,
1099:     ota_package_id uuid NOT NULL,
1100:     ota_package_update_time bigint NOT NULL,
1101:     CONSTRAINT device_group_ota_package_unq_key UNIQUE (group_id, ota_package_type),
1102:     CONSTRAINT fk_ota_package_device_group_ota_package FOREIGN KEY (ota_package_id) REFERENCES ota_package(id) ON DELETE CASCADE,
1103:     CONSTRAINT fk_entity_group_device_group_ota_package FOREIGN KEY (group_id) REFERENCES entity_group(id) ON DELETE CASCADE
1104: );
1105: 
1106: CREATE TABLE IF NOT EXISTS rpc (
1107:     id uuid NOT NULL CONSTRAINT rpc_pkey PRIMARY KEY,
1108:     created_time bigint NOT NULL,
1109:     tenant_id uuid NOT NULL,
1110:     device_id uuid NOT NULL,
1111:     expiration_time bigint NOT NULL,
1112:     request varchar(10000000) NOT NULL,
1113:     response varchar(10000000),
1114:     additional_info varchar(10000000),
1115:     status varchar(255) NOT NULL,
1116:     request_id integer,
1117:     oneway boolean
1118: );
1119: 
1120: CREATE OR REPLACE FUNCTION to_uuid(IN entity_id varchar, OUT uuid_id uuid) AS
1121: $$
1122: BEGIN
1123:     uuid_id := substring(entity_id, 8, 8) || '-' || substring(entity_id, 4, 4) || '-1' || substring(entity_id, 1, 3) ||
1124:                '-' || substring(entity_id, 16, 4) || '-' || substring(entity_id, 20, 12);
1125: END;
1126: $$ LANGUAGE plpgsql;
1127: 
1128: CREATE OR REPLACE PROCEDURE cleanup_edge_events_by_ttl(IN ttl bigint, INOUT deleted bigint)
1129:     LANGUAGE plpgsql AS
1130: $$
1131: DECLARE
1132:     ttl_ts bigint;
1133:     ttl_deleted_count bigint DEFAULT 0;
1134: BEGIN
1135:     IF ttl > 0 THEN
1136:         ttl_ts := (EXTRACT(EPOCH FROM current_timestamp) * 1000 - ttl::bigint * 1000)::bigint;
1137:         EXECUTE format(
1138:                 'WITH deleted AS (DELETE FROM edge_event WHERE ts < %L::bigint RETURNING *) SELECT count(*) FROM deleted', ttl_ts) into ttl_deleted_count;
1139:     END IF;
1140:     RAISE NOTICE 'Edge events removed by ttl: %', ttl_deleted_count;
1141:     deleted := ttl_deleted_count;
1142: END
1143: $$;
1144: 
1145: 
1146: CREATE TABLE IF NOT EXISTS user_auth_settings (
1147:     id uuid NOT NULL CONSTRAINT user_auth_settings_pkey PRIMARY KEY,
1148:     created_time bigint NOT NULL,
1149:     user_id uuid UNIQUE NOT NULL CONSTRAINT fk_user_auth_settings_user_id REFERENCES sc_user(id),
1150:     two_fa_settings varchar
1151: );
1152: 
1153: CREATE TABLE IF NOT EXISTS notification_target (
1154:     id UUID NOT NULL CONSTRAINT notification_target_pkey PRIMARY KEY,
1155:     created_time BIGINT NOT NULL,
1156:     tenant_id UUID NOT NULL,
1157:     name VARCHAR(255) NOT NULL,
1158:     configuration VARCHAR(10000) NOT NULL,
1159:     external_id UUID,
1160:     CONSTRAINT uq_notification_target_name UNIQUE (tenant_id, name),
1161:     CONSTRAINT uq_notification_target_external_id UNIQUE (tenant_id, external_id)
1162: );
1163: 
1164: CREATE TABLE IF NOT EXISTS notification_template (
1165:     id UUID NOT NULL CONSTRAINT notification_template_pkey PRIMARY KEY,
1166:     created_time BIGINT NOT NULL,
1167:     tenant_id UUID NOT NULL,
1168:     name VARCHAR(255) NOT NULL,
1169:     notification_type VARCHAR(50) NOT NULL,
1170:     configuration VARCHAR(10000000) NOT NULL,
1171:     external_id UUID,
1172:     CONSTRAINT uq_notification_template_name UNIQUE (tenant_id, name),
1173:     CONSTRAINT uq_notification_template_external_id UNIQUE (tenant_id, external_id)
1174: );
1175: 
1176: CREATE TABLE IF NOT EXISTS notification_rule (
1177:     id UUID NOT NULL CONSTRAINT notification_rule_pkey PRIMARY KEY,
1178:     created_time BIGINT NOT NULL,
1179:     tenant_id UUID NOT NULL,
1180:     name VARCHAR(255) NOT NULL,
1181:     enabled BOOLEAN NOT NULL DEFAULT true,
1182:     template_id UUID NOT NULL CONSTRAINT fk_notification_rule_template_id REFERENCES notification_template(id),
1183:     trigger_type VARCHAR(50) NOT NULL,
1184:     trigger_config VARCHAR(1000) NOT NULL,
1185:     recipients_config VARCHAR(10000) NOT NULL,
1186:     additional_config VARCHAR(255),
1187:     external_id UUID,
1188:     CONSTRAINT uq_notification_rule_name UNIQUE (tenant_id, name),
1189:     CONSTRAINT uq_notification_rule_external_id UNIQUE (tenant_id, external_id)
1190: );
1191: 
1192: CREATE TABLE IF NOT EXISTS notification_request (
1193:     id UUID NOT NULL CONSTRAINT notification_request_pkey PRIMARY KEY,
1194:     created_time BIGINT NOT NULL,
1195:     tenant_id UUID NOT NULL,
1196:     targets VARCHAR(10000) NOT NULL,
1197:     template_id UUID,
1198:     template VARCHAR(10000000),
1199:     info VARCHAR(1000000),
1200:     additional_config VARCHAR(1000),
1201:     originator_entity_id UUID,
1202:     originator_entity_type VARCHAR(32),
1203:     rule_id UUID NULL,
1204:     status VARCHAR(32),
1205:     stats VARCHAR(10000)
1206: );
1207: 
1208: CREATE TABLE IF NOT EXISTS notification (
1209:     id UUID NOT NULL,
1210:     created_time BIGINT NOT NULL,
1211:     request_id UUID,
1212:     recipient_id UUID NOT NULL,
1213:     type VARCHAR(50) NOT NULL,
1214:     delivery_method VARCHAR(50) NOT NULL,
1215:     subject VARCHAR(255),
1216:     body VARCHAR(1000) NOT NULL,
1217:     additional_config VARCHAR(1000),
1218:     status VARCHAR(32)
1219: ) PARTITION BY RANGE (created_time);
1220: 
1221: CREATE TABLE IF NOT EXISTS user_settings (
1222:     user_id uuid NOT NULL,
1223:     type VARCHAR(50) NOT NULL,
1224:     settings jsonb,
1225:     CONSTRAINT fk_user_id FOREIGN KEY (user_id) REFERENCES sc_user(id) ON DELETE CASCADE,
1226:     CONSTRAINT user_settings_pkey PRIMARY KEY (user_id, type)
1227: );
1228: 
1229: CREATE TABLE IF NOT EXISTS white_labeling (
1230:     tenant_id UUID NOT NULL,
1231:     customer_id UUID NOT NULL default '13814000-1dd2-11b2-8080-808080808080',
1232:     type VARCHAR(30),
1233:     settings VARCHAR(10000000),
1234:     domain_id UUID,
1235:     CONSTRAINT white_labeling_pkey PRIMARY KEY (tenant_id, customer_id, type),
1236:     CONSTRAINT white_labeling_domain_id_type_key UNIQUE (type, domain_id),
1237:     CONSTRAINT fk_white_labeling_domain_id FOREIGN KEY (domain_id) REFERENCES domain(id)
1238: );
1239: 
1240: CREATE TABLE IF NOT EXISTS custom_menu (
1241:     id uuid NOT NULL CONSTRAINT custom_menu_pkey PRIMARY KEY,
1242:     created_time bigint NOT NULL,
1243:     tenant_id UUID NOT NULL,
1244:     customer_id UUID NOT NULL default '13814000-1dd2-11b2-8080-808080808080',
1245:     name varchar(255) NOT NULL,
1246:     scope VARCHAR(16),
1247:     assignee_type VARCHAR(16),
1248:     user_group_names text[],
1249:     config VARCHAR(10000000)
1250: );
1251: 
1252: CREATE TABLE IF NOT EXISTS alarm_types (
1253:     tenant_id uuid NOT NULL,
1254:     type varchar(255) NOT NULL,
1255:     CONSTRAINT tenant_id_type_unq_key UNIQUE (tenant_id, type),
1256:     CONSTRAINT fk_entity_tenant_id FOREIGN KEY (tenant_id) REFERENCES tenant(id) ON DELETE CASCADE
1257: );
1258: 
1259: CREATE TABLE IF NOT EXISTS queue_stats (
1260:     id uuid NOT NULL CONSTRAINT queue_stats_pkey PRIMARY KEY,
1261:     created_time bigint NOT NULL,
1262:     tenant_id uuid NOT NULL,
1263:     queue_name varchar(255) NOT NULL,
1264:     service_id varchar(255) NOT NULL,
1265:     CONSTRAINT queue_stats_name_unq_key UNIQUE (tenant_id, queue_name, service_id)
1266: );
1267: 
1268: CREATE TABLE IF NOT EXISTS custom_translation (
1269:     tenant_id UUID NOT NULL,
1270:     customer_id UUID NOT NULL default '13814000-1dd2-11b2-8080-808080808080',
1271:     locale_code VARCHAR(10),
1272:     value VARCHAR(1000000),
1273:     CONSTRAINT custom_translation_pkey PRIMARY KEY (tenant_id, customer_id, locale_code)
1274: );
1275: 
1276: CREATE TABLE IF NOT EXISTS qr_code_settings (
1277:     id uuid NOT NULL CONSTRAINT qr_code_settings_pkey PRIMARY KEY,
1278:     created_time bigint NOT NULL,
1279:     tenant_id uuid NOT NULL,
1280:     use_system_settings boolean,
1281:     use_default_app boolean,
1282:     android_enabled boolean,
1283:     ios_enabled boolean,
1284:     mobile_app_bundle_id uuid,
1285:     qr_code_config VARCHAR(100000),
1286:     CONSTRAINT qr_code_settings_tenant_id_unq_key UNIQUE (tenant_id)
1287: );
1288: 
1289: CREATE TABLE IF NOT EXISTS calculated_field (
1290:     id uuid NOT NULL CONSTRAINT calculated_field_pkey PRIMARY KEY,
1291:     created_time bigint NOT NULL,
1292:     tenant_id uuid NOT NULL,
1293:     entity_type VARCHAR(32),
1294:     entity_id uuid NOT NULL,
1295:     type varchar(32) NOT NULL,
1296:     name varchar(255) NOT NULL,
1297:     configuration_version int DEFAULT 0,
1298:     configuration varchar(1000000),
1299:     version BIGINT DEFAULT 1,
1300:     debug_settings varchar(1024),
1301:     additional_info varchar,
1302:     CONSTRAINT calculated_field_unq_key UNIQUE (entity_id, type, name)
1303: );
1304: 
1305: CREATE TABLE IF NOT EXISTS cf_debug_event (
1306:     id uuid NOT NULL,
1307:     tenant_id uuid NOT NULL ,
1308:     ts bigint NOT NULL,
1309:     entity_id uuid NOT NULL, -- calculated field id
1310:     service_id varchar,
1311:     cf_id uuid NOT NULL,
1312:     e_entity_id uuid, -- target entity id
1313:     e_entity_type varchar,
1314:     e_msg_id uuid,
1315:     e_msg_type varchar,
1316:     e_args varchar,
1317:     e_result varchar,
1318:     e_error varchar
1319: ) PARTITION BY RANGE (ts);
1320: 
1321: CREATE TABLE IF NOT EXISTS job (
1322:     id uuid NOT NULL CONSTRAINT job_pkey PRIMARY KEY,
1323:     created_time bigint NOT NULL,
1324:     tenant_id uuid NOT NULL,
1325:     customer_id uuid,
1326:     type varchar NOT NULL,
1327:     key varchar NOT NULL,
1328:     entity_id uuid NOT NULL,
1329:     entity_type varchar NOT NULL,
1330:     status varchar NOT NULL,
1331:     configuration varchar NOT NULL,
1332:     result varchar
1333: );
1334: 
1335: CREATE TABLE IF NOT EXISTS report_template (
1336:     id uuid NOT NULL CONSTRAINT report_template_pkey PRIMARY KEY,
1337:     created_time bigint NOT NULL,
1338:     tenant_id uuid,
1339:     customer_id uuid,
1340:     name varchar(255),
1341:     format varchar,
1342:     type varchar(255),
1343:     description varchar(1024),
1344:     configuration varchar(10000000),
1345:     external_id uuid,
1346:     version BIGINT DEFAULT 1,
1347:     CONSTRAINT report_template_external_id_unq_key UNIQUE (tenant_id, external_id)
1348: );
1349: 
1350: CREATE TABLE IF NOT EXISTS report (
1351:     id uuid NOT NULL,
1352:     created_time bigint NOT NULL,
1353:     tenant_id uuid NOT NULL,
1354:     customer_id uuid,
1355:     template_id uuid,
1356:     format varchar,
1357:     name varchar,
1358:     user_id uuid NOT NULL,
1359:     public_key varchar(32),
1360:     is_public boolean DEFAULT false,
1361:     data bytea,
1362:     CONSTRAINT fk_report_template FOREIGN KEY (template_id) REFERENCES report_template(id) ON DELETE SET NULL
1363: ) PARTITION BY RANGE (created_time);
1364: 
1365: CREATE TABLE IF NOT EXISTS ai_model (
1366:     id              UUID          NOT NULL PRIMARY KEY,
1367:     external_id     UUID,
1368:     created_time    BIGINT        NOT NULL,
1369:     tenant_id       UUID          NOT NULL,
1370:     version         BIGINT        NOT NULL DEFAULT 1,
1371:     name            VARCHAR(255)  NOT NULL,
1372:     configuration   JSONB         NOT NULL,
1373:     CONSTRAINT ai_model_name_unq_key        UNIQUE (tenant_id, name),
1374:     CONSTRAINT ai_model_external_id_unq_key UNIQUE (tenant_id, external_id)
1375: );
1376: 
1377: CREATE TABLE IF NOT EXISTS iot_hub_installed_item (
1378:     id              UUID          NOT NULL PRIMARY KEY,
1379:     created_time    BIGINT        NOT NULL,
1380:     tenant_id       UUID          NOT NULL,
1381:     item_id         UUID          NOT NULL,
1382:     item_version_id UUID          NOT NULL,
1383:     item_name       VARCHAR       NOT NULL,
1384:     item_type       VARCHAR       NOT NULL,
1385:     version         VARCHAR       NOT NULL,
1386:     descriptor      JSONB         NOT NULL
1387: );
1388: 
1389: CREATE TABLE IF NOT EXISTS simulation_history (
1390:     run_id UUID NOT NULL CONSTRAINT simulation_history_pkey PRIMARY KEY,
1391:     tenant_id UUID NOT NULL,
1392:     user_id UUID NOT NULL,
1393:     case_id VARCHAR(128) NOT NULL,
1394:     load_factor DOUBLE PRECISION,
1395:     loads_json VARCHAR(512),
1396:     created_at BIGINT NOT NULL,
1397:     status VARCHAR(32) NOT NULL,
1398:     result_json VARCHAR(8192),
1399:     error_code VARCHAR(64),
1400:     CONSTRAINT simulation_history_case_input_check CHECK (
1401:         (case_id = 'two-bus-20kv-v1' AND load_factor IS NOT NULL AND load_factor >= 0.5 AND load_factor <= 1.5
1402:          AND loads_json IS NULL) OR
1403:         (case_id = 'three-bus-20kv-v1' AND load_factor IS NULL AND loads_json IS NOT NULL
1404:          AND octet_length(loads_json) <= 512)
1405:     ),
1406:     CONSTRAINT simulation_history_outcome_check CHECK (
1407:         (status = 'SUCCESS' AND result_json IS NOT NULL AND octet_length(result_json) <= 8192 AND error_code IS NULL) OR
1408:         (status IN ('INVALID_INPUT', 'UNKNOWN_CASE', 'PAYLOAD_TOO_LARGE', 'UNSUPPORTED_MEDIA_TYPE', 'NOT_CONVERGED',
1409:                     'SIMULATION_BAD_RESPONSE', 'SIMULATION_UNAVAILABLE', 'SIMULATION_TIMEOUT')
1410:          AND result_json IS NULL AND error_code = status)
1411:     )
1412: );

(End of file - total 1412 lines)
</content>
```

## 工具调用 · `grep`

调用 ID：`call_00_PyPOQCg4VVhc5praDK958343`

```text
{
  "pattern": "simulation_history",
  "path": "app/deliverable/core/src",
  "include": "*.sql"
}
```

### 实际结果 · `grep` · `call_00_PyPOQCg4VVhc5praDK958343`

```text
Found 21 matches

app/deliverable/core/src/dao/src/main/resources/sql/schema-entities-idx.sql
Line 186: CREATE INDEX IF NOT EXISTS idx_simulation_history_owner_page
Line 187:     ON simulation_history(tenant_id, user_id, created_at DESC, run_id DESC);
Line 189: CREATE INDEX IF NOT EXISTS idx_simulation_history_owner_run
Line 190:     ON simulation_history(tenant_id, user_id, run_id);

app/deliverable/core/src/dao/src/main/resources/sql/schema-entities.sql
Line 1389: CREATE TABLE IF NOT EXISTS simulation_history (
Line 1390:     run_id UUID NOT NULL CONSTRAINT simulation_history_pkey PRIMARY KEY,
Line 1400:     CONSTRAINT simulation_history_case_input_check CHECK (
Line 1406:     CONSTRAINT simulation_history_outcome_check CHECK (

app/deliverable/core/src/application/src/main/data/upgrade/lts/4.4.3.0/schema_update.sql
Line 9: ALTER TABLE simulation_history ADD COLUMN IF NOT EXISTS loads_json VARCHAR(512);
Line 10: ALTER TABLE simulation_history ALTER COLUMN load_factor DROP NOT NULL;
Line 11: ALTER TABLE simulation_history DROP CONSTRAINT IF EXISTS simulation_history_load_factor_check;
Line 12: ALTER TABLE simulation_history DROP CONSTRAINT IF EXISTS simulation_history_case_input_check;
Line 13: ALTER TABLE simulation_history ADD CONSTRAINT simulation_history_case_input_check CHECK (

app/deliverable/core/src/application/src/main/data/upgrade/lts/4.4.2.0/schema_update.sql
Line 9: CREATE TABLE IF NOT EXISTS simulation_history (
Line 10:     run_id UUID NOT NULL CONSTRAINT simulation_history_pkey PRIMARY KEY,
Line 19:     CONSTRAINT simulation_history_load_factor_check CHECK (load_factor >= 0.5 AND load_factor <= 1.5),
Line 20:     CONSTRAINT simulation_history_outcome_check CHECK (
Line 28: CREATE INDEX IF NOT EXISTS idx_simulation_history_owner_page
Line 29:     ON simulation_history(tenant_id, user_id, created_at DESC, run_id DESC);
Line 31: CREATE INDEX IF NOT EXISTS idx_simulation_history_owner_run
Line 32:     ON simulation_history(tenant_id, user_id, run_id);
```

## 工具调用 · `bash`

调用 ID：`call_01_bNg6GehQHTkTqmlbnb4S8928`

```text
{
  "description": "Read schema and upgrade evidence files",
  "command": "cd records/sprint-3/B3/20261219-sprint3 && for f in fresh-schema.txt upgraded-schema.txt upgrade-before.txt upgrade-migration.txt upgrade-retry.txt database-constraints.txt; do echo \"=== $f ===\"; cat \"$f\"; done"
}
```

### 实际结果 · `bash` · `call_01_bNg6GehQHTkTqmlbnb4S8928`

```text
=== fresh-schema.txt ===
schema_version=4004003000
columns=run_id:uuid:NO,tenant_id:uuid:NO,user_id:uuid:NO,case_id:character varying:NO,load_factor:double precision:YES,loads_json:character varying:YES,created_at:bigint:NO,status:character varying:NO,result_json:character varying:YES,error_code:character varying:YES
constraints=simulation_history_case_input_check,simulation_history_outcome_check,simulation_history_pkey
indexes=idx_simulation_history_owner_page,idx_simulation_history_owner_run,simulation_history_pkey
=== upgraded-schema.txt ===
schema_version=4004003000
columns=run_id:uuid:NO,tenant_id:uuid:NO,user_id:uuid:NO,case_id:character varying:NO,load_factor:double precision:YES,created_at:bigint:NO,status:character varying:NO,result_json:character varying:YES,error_code:character varying:YES,loads_json:character varying:YES
constraints=simulation_history_case_input_check,simulation_history_outcome_check,simulation_history_pkey
indexes=idx_simulation_history_owner_page,idx_simulation_history_owner_run,simulation_history_pkey
rows=10000000-0000-0000-0000-000000000001|11111111-1111-1111-1111-111111111111|22222222-2222-2222-2222-222222222222|two-bus-20kv-v1|1.25|NULL|SUCCESS|NULL|265
10000000-0000-0000-0000-000000000002|11111111-1111-1111-1111-111111111111|22222222-2222-2222-2222-222222222222|two-bus-20kv-v1|0.5|NULL|NOT_CONVERGED|NOT_CONVERGED|NULL
=== upgrade-before.txt ===
schema_version=4004002000
history_columns=run_id,tenant_id,user_id,case_id,load_factor,created_at,status,result_json,error_code
history_rows_before=0
updated_rows=1
updated_rows=1
rows_after_fixture=2
10000000-0000-0000-0000-000000000001|two-bus-20kv-v1|1.25|SUCCESS|NULL|265
null
=== upgrade-migration.txt ===
           main c.s.s.s.install.lts.MigrationService     : Discovered 10 migration(s): [4.2.2.3, 4.3.1.2, 4.3.1.3, 4.3.1.4, 4.3.1.5, 4.3.1.6, 4.4.0.0, 4.4.1.0, 4.4.2.0, 4.4.3.0]
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : Version increased from 4.4.2.0 to 4.4.3.0. Starting system data update.
er-108-thread-1 c.s.s.s.install.lts.MigrationService     : Applied SQL schema update from /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/target/sc-data/upgrade/lts/4.4.3.0/schema_update.sql
er-108-thread-1 c.s.s.s.install.lts.MigrationService     : Applied schema update 4.4.3.0
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : Updated sql database views
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : Updated sql database functions
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : System widget types: 0 created, 0 updated
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : System widget bundles: 5 updated
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : Created 0 new system images
er-108-thread-1 c.s.s.s.install.lts.MigrationService     : Applied migration 4.4.3.0
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : System data patch update completed successfully
           main c.s.server.SconnectServerApplication     : Started SconnectServerApplication in 21.612 seconds (process running for 22.157)
=== upgrade-retry.txt ===
           main c.s.s.s.install.lts.MigrationService     : Discovered 10 migration(s): [4.2.2.3, 4.3.1.2, 4.3.1.3, 4.3.1.4, 4.3.1.5, 4.3.1.6, 4.4.0.0, 4.4.1.0, 4.4.2.0, 4.4.3.0]
er-108-thread-1 c.s.s.s.install.lts.MigrationService     : Applied SQL schema update from /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/target/sc-data/upgrade/lts/4.4.3.0/schema_update.sql
er-108-thread-1 c.s.s.s.install.lts.MigrationService     : Applied schema update 4.4.3.0
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : Updated sql database views
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : Updated sql database functions
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : System widget types: 0 created, 0 updated
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : System widget bundles: 5 updated
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : Created 0 new system images
er-108-thread-1 c.s.s.s.install.lts.MigrationService     : Applied migration 4.4.3.0
er-108-thread-1 c.s.s.service.system.SystemPatchApplier  : System data patch update completed successfully
           main c.s.server.SconnectServerApplication     : Started SconnectServerApplication in 21.079 seconds (process running for 21.567)
=== database-constraints.txt ===
PASS two-bus with loads snapshot rejected with SQLState 23514
PASS two-bus missing factor rejected with SQLState 23514
PASS two-bus factor out of range rejected with SQLState 23514
PASS three-bus with factor rejected with SQLState 23514
PASS three-bus missing loads rejected with SQLState 23514
PASS three-bus oversized loads rejected with SQLState 22001
PASS unknown case rejected with SQLState 23514
PASS valid three-bus row accepted with null factor and canonical loads snapshot
```

## 工具调用 · `bash`

调用 ID：`call_00_wdhdVMNaOTtaTBn2yVLb2892`

```text
{
  "description": "Read HTTP verification, stored history, suite evidence",
  "command": "cd records/sprint-3/B3/20261219-sprint3 && for f in http-verification.txt stored-history.txt registered-java-suite.txt; do echo \"=== $f ===\"; cat \"$f\"; done"
}
```

### 实际结果 · `bash` · `call_00_wdhdVMNaOTtaTBn2yVLb2892`

```text
=== http-verification.txt ===
PASS engineer_a1 real password login
PASS engineer_a1 profile role
PASS engineer_a2 real password login
PASS engineer_a2 profile role
PASS engineer_b1 real password login
PASS engineer_b1 profile role
PASS legacy history page
PASS legacy list identity
PASS legacy list omits inapplicable loads
PASS legacy detail compatibility
PASS legacy detail omits loads
PASS two-bus factor regression
PASS two-bus shape preserved
PASS two-bus factor value
PASS default public fields
PASS default case and convergence
PASS default no loadFactor
PASS default returns submitted loads snapshot
PASS default bus IDs
PASS default line IDs
PASS default independent radial reference: A=0.998394606302 pu, B=0.997592311923 pu, LINE-1=60.39833371%, LINE-2=30.21130827%
PASS default detail stored result
PASS default detail no loadFactor
PASS B active raised public fields
PASS B active raised case and convergence
PASS B active raised no loadFactor
PASS B active raised returns submitted loads snapshot
PASS B active raised bus IDs
PASS B active raised line IDs
PASS B active raised independent radial reference: A=0.998141178157 pu, B=0.997087192485 pu, LINE-1=74.40536712%, LINE-2=44.28780619%
PASS B active raised detail stored result
PASS B active raised detail no loadFactor
PASS B reactive changed public fields
PASS B reactive changed case and convergence
PASS B reactive changed no loadFactor
PASS B reactive changed returns submitted loads snapshot
PASS B reactive changed bus IDs
PASS B reactive changed line IDs
PASS B reactive changed independent radial reference: A=0.998193884313 pu, B=0.997190783835 pu, LINE-1=62.32542308%, LINE-2=32.36578370%
PASS B reactive changed detail stored result
PASS B reactive changed detail no loadFactor
PASS B active and reactive public fields
PASS B active and reactive case and convergence
PASS B active and reactive no loadFactor
PASS B active and reactive returns submitted loads snapshot
PASS B active and reactive bus IDs
PASS B active and reactive line IDs
PASS B active and reactive independent radial reference: A=0.997940402686 pu, B=0.996685457652 pu, LINE-1=75.98704958%, LINE-2=45.79533704%
PASS B active and reactive detail stored result
PASS B active and reactive detail no loadFactor
PASS zero loads public fields
PASS zero loads case and convergence
PASS zero loads no loadFactor
PASS zero loads returns submitted loads snapshot
PASS zero loads bus IDs
PASS zero loads line IDs
PASS zero loads independent radial reference: A=1.000000000000 pu, B=1.000000000000 pu, LINE-1=0.00000000%, LINE-2=0.00000000%
PASS zero loads detail stored result
PASS zero loads detail no loadFactor
PASS reversed order and upper bounds public fields
PASS reversed order and upper bounds case and convergence
PASS reversed order and upper bounds no loadFactor
PASS reversed order and upper bounds returns submitted loads snapshot
PASS reversed order and upper bounds bus IDs
PASS reversed order and upper bounds line IDs
PASS reversed order and upper bounds independent radial reference: A=0.998390476879 pu, B=0.996783857763 pu, LINE-1=60.47162307%, LINE-2=60.47162307%
PASS reversed order and upper bounds detail stored result
PASS reversed order and upper bounds detail no loadFactor
PASS all three-bus values within tolerance: max voltage error=2.22e-16 pu, max loading error=4.65e-12 percentage points
PASS owner count before rejected requests
PASS reject missing loads HTTP status
PASS reject missing loads error code
PASS reject missing loads safe message
PASS reject mixed factor and loads HTTP status
PASS reject mixed factor and loads error code
PASS reject mixed factor and loads safe message
PASS reject two-bus mixed loads HTTP status
PASS reject two-bus mixed loads error code
PASS reject two-bus mixed loads safe message
PASS reject duplicate bus HTTP status
PASS reject duplicate bus error code
PASS reject duplicate bus safe message
PASS reject P above maximum HTTP status
PASS reject P above maximum error code
PASS reject P above maximum safe message
PASS reject Q above maximum HTTP status
PASS reject Q above maximum error code
PASS reject Q above maximum safe message
PASS reject boolean P HTTP status
PASS reject boolean P error code
PASS reject boolean P safe message
PASS reject forged owner HTTP status
PASS reject forged owner error code
PASS reject forged owner safe message
PASS reject unknown model with loads HTTP status
PASS reject unknown model with loads error code
PASS reject unknown model with loads safe message
PASS preserve G0 unknown case HTTP status
PASS preserve G0 unknown case error code
PASS preserve G0 unknown case safe message
PASS reject duplicate load key HTTP status
PASS reject duplicate load key error code
PASS reject duplicate load key safe message
PASS rejected requests leave history unchanged
PASS tenant B three-bus run
PASS same-tenant engineer A2 sees no A1 data
PASS tenant B sees only own record
PASS tenant B list shows model and snapshot
PASS tenant B list omits factor/result
PASS A2 cannot read A1 detail HTTP status
PASS A2 cannot read A1 detail error code
PASS A2 cannot read A1 detail safe message
PASS B1 cannot read A1 detail HTTP status
PASS B1 cannot read A1 detail error code
PASS B1 cannot read A1 detail safe message
PASS A1 cannot read B1 detail HTTP status
PASS A1 cannot read B1 detail error code
PASS A1 cannot read B1 detail safe message
PASS forged owner query ignored
PASS real stopped solver maps to 503 HTTP status
PASS real stopped solver maps to 503 error code
PASS real stopped solver maps to 503 safe message
PASS restored solver three-bus retry
PASS recovery snapshot
PASS failure and recovery both retained
PASS failed list summary
PASS failed list no loadFactor/result
PASS failed list snapshot
PASS failed detail status and code
PASS failed detail no result/loadFactor
PASS failed detail retains snapshot
PASS paging size=1 page=0
PASS paging size=1 page=1
PASS paging size=1 page=2
PASS paging size=1 page=3
PASS paging size=1 page=4
PASS paging size=1 page=5
PASS paging size=1 page=6
PASS paging size=1 page=7
PASS paging size=1 page=8
PASS paging size=1 page=9
PASS paging size=1 page=10
PASS paging size=1 order stable
PASS paging size=2 page=0
PASS paging size=2 page=1
PASS paging size=2 page=2
PASS paging size=2 page=3
PASS paging size=2 page=4
PASS paging size=2 page=5
PASS paging size=2 order stable
PASS paging size=3 page=0
PASS paging size=3 page=1
PASS paging size=3 page=2
PASS paging size=3 page=3
PASS paging size=3 page=4
PASS paging size=3 order stable
PASS paging size=100 page=0
PASS paging size=100 page=1
PASS paging size=100 order stable
PASS Sprint 3 real HTTP verification complete: 183 checks
=== stored-history.txt ===
total=11
three-bus-20kv-v1|rows=9|owners=2
two-bus-20kv-v1|rows=2|owners=1
10000000-0000-0000-0000-000000000099|two-bus-20kv-v1|factor=1.25|loads=NULL|status=SUCCESS|error=NULL|result_bytes=265
cff67bb3-9db6-4201-9f3e-d4f601eba997|two-bus-20kv-v1|factor=1.5|loads=NULL|status=SUCCESS|error=NULL|result_bytes=264
bf37fdce-aeb7-457c-abfb-985c0defffe9|three-bus-20kv-v1|factor=NULL|loads=[{"busId":"BUS-A","pMw":1.0,"qMvar":0.3},{"busId":"BUS-B","pMw":1.0,"qMvar":0.3}]|status=SUCCESS|error=NULL|result_bytes=434
7bb24bbb-8c26-4666-b126-0b762214ac1a|three-bus-20kv-v1|factor=NULL|loads=[{"busId":"BUS-A","pMw":1.0,"qMvar":0.3},{"busId":"BUS-B","pMw":1.5,"qMvar":0.3}]|status=SUCCESS|error=NULL|result_bytes=432
17d92742-7a33-4c2e-a6bf-29bb19037e91|three-bus-20kv-v1|factor=NULL|loads=[{"busId":"BUS-A","pMw":1.0,"qMvar":0.3},{"busId":"BUS-B","pMw":1.0,"qMvar":0.5}]|status=SUCCESS|error=NULL|result_bytes=435
e2f02287-bbd9-4f6d-a7fa-e4f5a5cb67f5|three-bus-20kv-v1|factor=NULL|loads=[{"busId":"BUS-A","pMw":1.0,"qMvar":0.3},{"busId":"BUS-B","pMw":1.5,"qMvar":0.5}]|status=SUCCESS|error=NULL|result_bytes=433
625246ec-6d44-405e-8c81-9a9fe03fe510|three-bus-20kv-v1|factor=NULL|loads=[{"busId":"BUS-A","pMw":0.0,"qMvar":0.0},{"busId":"BUS-B","pMw":0.0,"qMvar":0.0}]|status=SUCCESS|error=NULL|result_bytes=375
8a67fabd-3ee9-44d1-8314-d95c1b50652f|three-bus-20kv-v1|factor=NULL|loads=[{"busId":"BUS-B","pMw":2.0,"qMvar":0.6},{"busId":"BUS-A","pMw":0.0,"qMvar":0.0}]|status=SUCCESS|error=NULL|result_bytes=433
2371ecf4-aa8a-4663-9376-5fa104d552fd|three-bus-20kv-v1|factor=NULL|loads=[{"busId":"BUS-B","pMw":1.2,"qMvar":0.4},{"busId":"BUS-A","pMw":0.8,"qMvar":0.2}]|status=SUCCESS|error=NULL|result_bytes=432
ceb4d526-3789-4c04-8c0a-fe0c23d4b349|three-bus-20kv-v1|factor=NULL|loads=[{"busId":"BUS-A","pMw":0.8,"qMvar":0.2},{"busId":"BUS-B","pMw":0.3,"qMvar":0.1}]|status=SIMULATION_UNAVAILABLE|error=SIMULATION_UNAVAILABLE|result_bytes=0
d9f31368-edae-453c-a15a-069142c8af81|three-bus-20kv-v1|factor=NULL|loads=[{"busId":"BUS-A","pMw":0.8,"qMvar":0.2},{"busId":"BUS-B","pMw":0.3,"qMvar":0.1}]|status=SUCCESS|error=NULL|result_bytes=433
=== registered-java-suite.txt ===

=== java module tests
--- common/data: PermissionModelTest,SchedulerScheduleTest
--- common/transport/mqtt: MqttTopicMatchingTest
--- common/transport/lwm2m: LwM2MTopicParsingTest
--- application: ReportStoreContractTest,CustomerAssignmentRoutesTest,SimulationControllerTest,SimulationMulticaseControllerTest,SimulationHistoryControllerTest,SimulationHistoryServiceTest,SimulationHistorySchemaTest,SimulationClientTest,SimulationJwtTest,UserRoleAssignmentTest,SimulationEngineerValidatorTest,UnreadableRequestBodyHandlerTest,BaseControllerExceptionMappingTest
--- common/queue: PropertyUtilsTest,QueueKeyTest,PartitionChangeEventTest

== summary
  ok      java module tests
all suites passed
```

## 工具调用 · `bash`

调用 ID：`call_00_e0FoD0c4y2gtVYoD1qJj7482`

```text
{
  "description": "Extract module tests summary and red failures",
  "command": "cd records/sprint-3/B3/20261219-sprint3 && echo \"=== module-tests summary ===\"; grep -E \"Tests run:|BUILD (SUCCESS|FAILURE)\" module-tests.txt | tail -20; echo \"=== red.txt ===\"; grep -E \"Tests run:|FAIL|ERROR|BUILD\" red.txt | head -30"
}
```

### 实际结果 · `bash` · `call_00_e0FoD0c4y2gtVYoD1qJj7482`

```text
=== module-tests summary ===
[INFO] Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.780 s -- in com.sconnect.server.dao.service.validator.SimulationEngineerValidatorTest
[INFO] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.138 s -- in com.sconnect.server.controller.UserRoleAssignmentTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.016 s -- in com.sconnect.server.controller.BaseControllerExceptionMappingTest
[INFO] Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.267 s -- in com.sconnect.server.controller.SimulationMulticaseControllerTest
[INFO] Tests run: 1, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.067 s -- in com.sconnect.server.controller.SimulationJwtTest
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.130 s -- in com.sconnect.server.controller.SimulationHistoryControllerTest
[INFO] Tests run: 7, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.152 s -- in com.sconnect.server.controller.CustomerAssignmentRoutesTest
[INFO] Tests run: 5, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.095 s -- in com.sconnect.server.controller.ReportStoreContractTest
[INFO] Tests run: 13, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1.175 s -- in com.sconnect.server.controller.SimulationControllerTest
[INFO] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.006 s -- in com.sconnect.server.service.simulation.SimulationHistorySchemaTest
[INFO] Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.009 s -- in com.sconnect.server.service.simulation.SimulationHistoryServiceTest
[INFO] Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1.262 s -- in com.sconnect.server.service.simulation.SimulationClientTest
[INFO] Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.725 s -- in com.sconnect.server.exception.UnreadableRequestBodyHandlerTest
[INFO] Tests run: 56, Failures: 0, Errors: 0, Skipped: 0
[INFO] BUILD SUCCESS
=== red.txt ===
15:16:16,065 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.apache.catalina.loader.WebappClassLoaderBase] to ERROR
15:16:16,065 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.service.queue.DefaultScClusterService] to ERROR
15:16:16,065 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.service.security.auth.jwt.settings.DefaultJwtSettingsService] to ERROR
15:16:16,065 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [io.micrometer.core.instrument.binder.cache.CaffeineCacheMetrics] to ERROR
[ERROR] Tests run: 6, Failures: 5, Errors: 0, Skipped: 0, Time elapsed: 0.424 s <<< FAILURE! -- in com.sconnect.server.controller.SimulationMulticaseControllerTest
[ERROR] com.sconnect.server.controller.SimulationMulticaseControllerTest.acceptedThreeBusFailureRetainsTheSubmittedLoadsSnapshot -- Time elapsed: 0.239 s <<< FAILURE!
[ERROR] com.sconnect.server.controller.SimulationMulticaseControllerTest.threeBusRejectsEveryInvalidDownstreamResultShape -- Time elapsed: 0.003 s <<< FAILURE!
[ERROR] com.sconnect.server.controller.SimulationMulticaseControllerTest.malformedOrMixedModelInputsAreRejectedBeforeDispatchOrHistory -- Time elapsed: 0.003 s <<< FAILURE!
[ERROR] com.sconnect.server.controller.SimulationMulticaseControllerTest.reversedOrderAndClosedRangeBoundariesAreAcceptedAndSnapshotKeepsValues -- Time elapsed: 0.002 s <<< FAILURE!
[ERROR] com.sconnect.server.controller.SimulationMulticaseControllerTest.threeBusLoadsAreValidatedForwardedAndReturnedWithoutLoadFactor -- Time elapsed: 0.021 s <<< FAILURE!
[ERROR] Failures: 
[ERROR]   SimulationMulticaseControllerTest.acceptedThreeBusFailureRetainsTheSubmittedLoadsSnapshot:223 expected: <422> but was: <400>
[ERROR]   SimulationMulticaseControllerTest.malformedOrMixedModelInputsAreRejectedBeforeDispatchOrHistory:212->assertInvalid:111 invalid[0]: {"caseId":"three-bus-20kv-v1"} ==> expected: <400> but was: <404>
[ERROR]   SimulationMulticaseControllerTest.reversedOrderAndClosedRangeBoundariesAreAcceptedAndSnapshotKeepsValues:161 {"caseId":"three-bus-20kv-v1","loads":[{"busId":"BUS-B","pMw":2,"qMvar":0.6},{"busId":"BUS-A","pMw":0,"qMvar":0}]} ==> expected: <200> but was: <400>
[ERROR]   SimulationMulticaseControllerTest.threeBusLoadsAreValidatedForwardedAndReturnedWithoutLoadFactor:121 {"error":{"code":"INVALID_INPUT","message":"输入参数错误"}} ==> expected: <200> but was: <400>
[ERROR]   SimulationMulticaseControllerTest.threeBusRejectsEveryInvalidDownstreamResultShape:260 {"caseId":"other-model","converged":true,
[ERROR] Tests run: 6, Failures: 5, Errors: 0, Skipped: 0
[INFO] BUILD FAILURE
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-surefire-plugin:3.5.4:test (default-test) on project application: There are test failures.
[ERROR] 
[ERROR] See /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/target/surefire-reports for the individual test results.
[ERROR] See dump files (if any exist) [date].dump, [date]-jvmRun[N].dump and [date].dumpstream.
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
```

## 工具调用 · `bash`

调用 ID：`call_01_E0h6jMBpqRLsZ2dHrfb77013`

```text
{
  "description": "Inspect http evidence JSON structure",
  "command": "cd records/sprint-3/B3/20261219-sprint3 && python3 -c \"\nimport json\nd=json.load(open('http-evidence.json'))\nprint(type(d), list(d)[:20] if isinstance(d,dict) else len(d))\nprint(json.dumps(d, ensure_ascii=False)[:1500])\n\""
}
```

### 实际结果 · `bash` · `call_01_E0h6jMBpqRLsZ2dHrfb77013`

```text
<class 'dict'> ['twoBus', 'threeBus', 'checks', 'legacy', 'maxReferenceErrors', 'tenantB', 'failedThreeBus', 'recoveryThreeBus', 'finalA1Total']
{"twoBus": [{"runId": "cff67bb3-9db6-4201-9f3e-d4f601eba997", "caseId": "two-bus-20kv-v1", "loadFactor": 1.5, "converged": true, "buses": [{"id": "BUS-SLACK", "voltagePu": 1.0}, {"id": "BUS-LOAD", "voltagePu": 0.9987977407815526}], "lines": [{"id": "LINE-1", "loadingPercent": 45.26227028175638}]}], "threeBus": [{"runId": "bf37fdce-aeb7-457c-abfb-985c0defffe9", "caseId": "three-bus-20kv-v1", "loads": [{"busId": "BUS-A", "pMw": 1.0, "qMvar": 0.3}, {"busId": "BUS-B", "pMw": 1.0, "qMvar": 0.3}], "converged": true, "buses": [{"id": "BUS-SLACK", "voltagePu": 1.0}, {"id": "BUS-A", "voltagePu": 0.9983946063017791}, {"id": "BUS-B", "voltagePu": 0.9975923119229435}], "lines": [{"id": "LINE-1", "loadingPercent": 60.39833371064255}, {"id": "LINE-2", "loadingPercent": 30.211308273432692}]}, {"runId": "7bb24bbb-8c26-4666-b126-0b762214ac1a", "caseId": "three-bus-20kv-v1", "loads": [{"busId": "BUS-A", "pMw": 1.0, "qMvar": 0.3}, {"busId": "BUS-B", "pMw": 1.5, "qMvar": 0.3}], "converged": true, "buses": [{"id": "BUS-SLACK", "voltagePu": 1.0}, {"id": "BUS-A", "voltagePu": 0.9981411781570202}, {"id": "BUS-B", "voltagePu": 0.9970871924852005}], "lines": [{"id": "LINE-1", "loadingPercent": 74.4053671238576}, {"id": "LINE-2", "loadingPercent": 44.28780618631737}]}, {"runId": "17d92742-7a33-4c2e-a6bf-29bb19037e91", "caseId": "three-bus-20kv-v1", "loads": [{"busId": "BUS-A", "pMw": 1.0, "qMvar": 0.3}, {"busId": "BUS-B", "pMw": 1.0, "qMvar": 0.5}], "converged": true, "buses": [{"id": "BUS-SLACK", "vol
```

## 工具调用 · `bash`

调用 ID：`call_00_KBkam2M9qwPhf8gh3OZN6561`

```text
{
  "description": "Check auth tests for run and history endpoints",
  "command": "cd app/deliverable/core/src/application/src/test/java/com/sconnect/server && grep -n \"401\\|403\\|isForbidden\\|isUnauthorized\\|anonymous\\|Anonymous\\|TENANT_ADMIN\\|SYS_ADMIN\\|CUSTOMER_USER\" controller/SimulationControllerTest.java controller/SimulationMulticaseControllerTest.java controller/SimulationHistoryControllerTest.java controller/SimulationJwtTest.java 2>/dev/null | head -40"
}
```

### 实际结果 · `bash` · `call_00_KBkam2M9qwPhf8gh3OZN6561`

```text
controller/SimulationControllerTest.java:172:        for (String role : new String[]{"CUSTOMER_USER", "SYS_ADMIN", "TENANT_ADMIN"}) {
controller/SimulationHistoryControllerTest.java:167:        for (String role : new String[]{"CUSTOMER_USER", "SYS_ADMIN", "TENANT_ADMIN"}) {
controller/SimulationJwtTest.java:32:        for (var role : new Authority[]{Authority.SIMULATION_ENGINEER, Authority.TENANT_ADMIN, Authority.CUSTOMER_USER, Authority.SYS_ADMIN}) {
controller/SimulationJwtTest.java:36:            user.setTenantId(role == Authority.SYS_ADMIN ? TenantId.SYS_TENANT_ID : TenantId.fromUUID(UUID.randomUUID()));
```

## 工具调用 · `bash`

调用 ID：`call_01_zhyZcUkRWQARaWL7UGd39515`

```text
{
  "description": "Check history service and controller test method names",
  "command": "cd app/deliverable/core/src/application/src/test/java/com/sconnect/server && grep -n \"void \\|@Test\" service/simulation/SimulationHistoryServiceTest.java | head -30; echo ===; grep -n \"void \" controller/SimulationHistoryControllerTest.java"
}
```

### 实际结果 · `bash` · `call_01_zhyZcUkRWQARaWL7UGd39515`

```text
31:    void setUp() {
41:    @Test
42:    void storesSuccessAndFailureOutcomesAndScopesLookupsToTheirOwner() {
65:    @Test
66:    void acceptsResultAt8192Utf8BytesAndRejectsOneByteMore() {
85:    @Test
86:    void rejectsInvalidRecordsBeforeTheyReachTheDao() {
118:    @Test
119:    void rejectsInvalidIdentityAndPageBoundsBeforeQuerying() {
135:    @Test
136:    void enforcesExactlyOneSnapshotKindPerCaseAndLoadsByteLimit() {
163:    @Test
164:    void wrapsStorageFailureWithAFixedSafeMessageAndPreservesTheCause() {
168:            public void save(SimulationHistoryRecord record) {
===
41:    void setUp() {
47:    void tearDown() {
68:    void listIsStableDescendingAndPagedFromZero() {
103:    void detailAndListAreScopedToAuthenticatedTenantAndUser() {
147:    void invalidPaginationAndRunIdAreRejectedSafely() {
162:    void methodSecurityAllowsOnlyEngineerRole() {
```

## 工具调用 · `read`

调用 ID：`call_00_YCaJZzJkEAoqIHqVgtzP3498`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationHistoryControllerTest.java",
  "offset": 147,
  "limit": 50
}
```

## 工具调用 · `read`

调用 ID：`call_01_e3CwBpGzUlNiGo9SvarJ1731`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java",
  "offset": 160,
  "limit": 45
}
```

### 实际结果 · `read` · `call_00_YCaJZzJkEAoqIHqVgtzP3498`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationHistoryControllerTest.java</path>
<type>file</type>
<content>
147:     void invalidPaginationAndRunIdAreRejectedSafely() {
148:         for (int[] parameters : new int[][]{{-1, 20}, {0, 0}, {0, 101}, {-1, 101}}) {
149:             var response = controller.list(parameters[0], parameters[1], engineer);
150:             assertEquals(400, response.getStatusCode().value());
151:             assertEquals("INVALID_INPUT", mapper.valueToTree(response.getBody()).at("/error/code").asText());
152:         }
153:         var invalidId = controller.detail("not-a-uuid", engineer);
154:         assertEquals(400, invalidId.getStatusCode().value());
155:         assertEquals("INVALID_INPUT", mapper.valueToTree(invalidId.getBody()).at("/error/code").asText());
156:         var nonCanonicalId = controller.detail("1-1-1-1-1", engineer);
157:         assertEquals(400, nonCanonicalId.getStatusCode().value());
158:         assertEquals("INVALID_INPUT", mapper.valueToTree(nonCanonicalId.getBody()).at("/error/code").asText());
159:     }
160: 
161:     @Test
162:     void methodSecurityAllowsOnlyEngineerRole() {
163:         var factory = new ProxyFactory(controller);
164:         factory.setProxyTargetClass(true);
165:         factory.addAdvisor(AuthorizationManagerBeforeMethodInterceptor.preAuthorize());
166:         var secured = (SimulationHistoryController) factory.getProxy();
167:         for (String role : new String[]{"CUSTOMER_USER", "SYS_ADMIN", "TENANT_ADMIN"}) {
168:             SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(engineer, null, role));
169:             assertThrows(AccessDeniedException.class, () -> secured.list(0, 20, engineer));
170:             assertThrows(AccessDeniedException.class, () -> secured.detail(UUID.randomUUID().toString(), engineer));
171:         }
172:         SecurityContextHolder.getContext().setAuthentication(
173:                 new TestingAuthenticationToken(engineer, null, "SIMULATION_ENGINEER"));
174:         assertEquals(200, secured.list(0, 20, engineer).getStatusCode().value());
175:     }
176: }

(End of file - total 176 lines)
</content>
```

### 实际结果 · `read` · `call_01_e3CwBpGzUlNiGo9SvarJ1731`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java</path>
<type>file</type>
<content>
160:     private static String errorBody(String code) {
161:         return "{\"error\":{\"code\":\"" + code
162:                 + "\",\"message\":\"internal.invalid secret-token http://downstream\"}}";
163:     }
164: 
165:     @Test
166:     void methodSecurityAllowsOnlyTenantBoundEngineerBeforeDispatch() {
167:         var factory = new ProxyFactory(controller);
168:         factory.setProxyTargetClass(true);
169:         factory.addAdvisor(AuthorizationManagerBeforeMethodInterceptor.preAuthorize());
170:         var secured = (SimulationController) factory.getProxy();
171:         byte[] request = REQUEST.getBytes(StandardCharsets.UTF_8);
172:         for (String role : new String[]{"CUSTOMER_USER", "SYS_ADMIN", "TENANT_ADMIN"}) {
173:             SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(engineer, null, role));
174:             assertThrows(AccessDeniedException.class,
175:                     () -> secured.run(MediaType.APPLICATION_JSON_VALUE, request, engineer));
176:         }
177:         var invalidTenant = principal(TenantId.SYS_TENANT_ID);
178:         SecurityContextHolder.getContext().setAuthentication(
179:                 new TestingAuthenticationToken(invalidTenant, null, "SIMULATION_ENGINEER"));
180:         assertThrows(AccessDeniedException.class,
181:                 () -> secured.run(MediaType.APPLICATION_JSON_VALUE, request, invalidTenant));
182:         assertEquals(0, calls);
183: 
184:         SecurityContextHolder.getContext().setAuthentication(
185:                 new TestingAuthenticationToken(engineer, null, "SIMULATION_ENGINEER"));
186:         assertEquals(200, secured.run(MediaType.APPLICATION_JSON_VALUE, request, engineer).getStatusCode().value());
187:         assertEquals(1, calls);
188:     }
189: 
190:     @Test
191:     void fixedCaseReturnsPublicShapeDistinctRunIdsAndDefaultLoadFactor() {
192:         var first = controller.handle(REQUEST.getBytes(StandardCharsets.UTF_8), TENANT, USER);
193:         var second = controller.handle(REQUEST.getBytes(StandardCharsets.UTF_8), TENANT, USER);
194: 
195:         assertEquals(200, first.getStatusCode().value());
196:         JsonNode body = body(first);
197:         assertEquals(6, body.size());
198:         for (String field : List.of("runId", "caseId", "loadFactor", "converged", "buses", "lines")) {
199:             assertTrue(body.has(field));
200:         }
201:         UUID firstRun = UUID.fromString(body.get("runId").asText());
202:         UUID secondRun = UUID.fromString(body(second).get("runId").asText());
203:         assertNotEquals(firstRun, secondRun);
204:         assertEquals(CASE, body.get("caseId").asText());

(Showing lines 160-204 of 481. Use offset=205 to continue.)
</content>
```

## 工具调用 · `read`

调用 ID：`call_00_dHG3oE57YexYctrhiAqf5098`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java"
}
```

### 实际结果 · `read` · `call_00_dHG3oE57YexYctrhiAqf5098`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.sconnect.server.common.data.id.TenantId;
4: import com.sconnect.server.common.data.id.UserId;
5: import com.sconnect.server.common.data.security.Authority;
6: import com.sconnect.server.common.data.security.model.JwtSettings;
7: import com.sconnect.server.service.security.auth.jwt.settings.JwtSettingsService;
8: import com.sconnect.server.service.security.model.SecurityUser;
9: import com.sconnect.server.service.security.model.UserPrincipal;
10: import com.sconnect.server.service.security.model.token.JwtTokenFactory;
11: import com.sconnect.server.service.security.permission.UserPermissionsService;
12: import org.junit.jupiter.api.Test;
13: import org.springframework.security.core.AuthenticationException;
14: import java.security.SecureRandom;
15: import java.util.Base64;
16: import java.util.UUID;
17: import static org.junit.jupiter.api.Assertions.*;
18: import static org.mockito.Mockito.*;
19: 
20: class SimulationJwtTest {
21:     private JwtTokenFactory factory() {
22:         byte[] key = new byte[64];
23:         new SecureRandom().nextBytes(key);
24:         var settings = mock(JwtSettingsService.class);
25:         when(settings.getJwtSettings()).thenReturn(new JwtSettings(120, 600, "course-test", Base64.getEncoder().encodeToString(key)));
26:         return new JwtTokenFactory(settings, mock(UserPermissionsService.class));
27:     }
28: 
29:     @Test
30:     void signedTokensPreserveIdentityTenantAndRole() {
31:         var factory = factory();
32:         for (var role : new Authority[]{Authority.SIMULATION_ENGINEER, Authority.TENANT_ADMIN, Authority.CUSTOMER_USER, Authority.SYS_ADMIN}) {
33:             var user = new SecurityUser(new UserId(UUID.randomUUID()));
34:             user.setEmail("qa@example.invalid");
35:             user.setUserPrincipal(new UserPrincipal(UserPrincipal.Type.USER_NAME, user.getEmail()));
36:             user.setTenantId(role == Authority.SYS_ADMIN ? TenantId.SYS_TENANT_ID : TenantId.fromUUID(UUID.randomUUID()));
37:             user.setAuthority(role);
38:             user.setEnabled(true);
39:             String token = factory.createAccessJwtToken(user).token();
40:             var decoded = factory.parseAccessJwtToken(token);
41:             assertEquals(user.getId(), decoded.getId());
42:             assertEquals(user.getTenantId(), decoded.getTenantId());
43:             assertEquals(role, decoded.getAuthority());
44:             assertEquals(role.name(), decoded.getAuthorities().iterator().next().getAuthority());
45:             assertThrows(AuthenticationException.class, () -> factory().parseAccessJwtToken(token));
46:         }
47:     }
48: }

(End of file - total 48 lines)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_00_ebf7E6uuQlPsGDSJ2F1F7593`

```text
{
  "description": "Check reference service request capture and forwarding checks",
  "command": "cd records/sprint-3/B3/20261219-sprint3 && grep -n \"captured\\|received\\|downstream\\|internal\\|forward\\|request.*body\\|/simulate\" reference_service.py verify_sprint3.py | head -30"
}
```

### 实际结果 · `bash` · `call_00_ebf7E6uuQlPsGDSJ2F1F7593`

```text
reference_service.py:95:@app.post("/simulate")
verify_sprint3.py:25:        raise AssertionError(f"{label}: expected {expected!r}, received {actual!r}")
verify_sprint3.py:54:    for marker in ("internal", "secret", "http://", "Exception", "java."):
verify_sprint3.py:107:def forward_backward(loads):
verify_sprint3.py:195:        ref = forward_backward(snapshot)
verify_sprint3.py:276:    # Real accepted downstream failure retains the load snapshot, then the same service recovers.
```

## 工具调用 · `bash`

调用 ID：`call_01_767hO0Be5z2RjL36kQOM4594`

```text
{
  "description": "Check multicase test assertions on downstream payload",
  "command": "cd app/deliverable/core/src/application/src/test/java/com/sconnect/server && grep -n \"downstream\\|forward\\|captured\\|body()\\|lastBody\\|request\" controller/SimulationMulticaseControllerTest.java | head -25"
}
```

### 实际结果 · `bash` · `call_01_767hO0Be5z2RjL36kQOM4594`

```text
62:    private HttpServer downstream;
68:    private volatile String downstreamBody;
72:        downstream = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
73:        downstream.createContext("/run", exchange -> {
77:                byte[] bytes = downstreamBody.getBytes(StandardCharsets.UTF_8);
82:        downstream.start();
84:        downstreamBody = VALID_THREE_RESULT;
91:        URI endpoint = URI.create("http://127.0.0.1:" + downstream.getAddress().getPort() + "/run");
98:        downstream.stop(0);
187:            String request = "{\"caseId\":\"" + THREE + "\",\"loads\":" + loads + "}";
188:            var response = run(request);
189:            assertEquals(200, response.getStatusCode().value(), request);
249:        downstreamBody = "{\"error\":{\"code\":\"NOT_CONVERGED\",\"message\":\"internal secret\"}}";
292:            downstreamBody = bad;
305:        downstreamBody = """
```

## 工具调用 · `read`

调用 ID：`call_00_mIlgL7QWtLTq0gUVAdxz7673`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationMulticaseControllerTest.java",
  "offset": 100,
  "limit": 60
}
```

### 实际结果 · `read` · `call_00_mIlgL7QWtLTq0gUVAdxz7673`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationMulticaseControllerTest.java</path>
<type>file</type>
<content>
100: 
101:     private ResponseEntity<?> run(String json) {
102:         return controller.handle(json.getBytes(StandardCharsets.UTF_8), TENANT, USER);
103:     }
104: 
105:     private JsonNode body(ResponseEntity<?> response) {
106:         return mapper.valueToTree(response.getBody());
107:     }
108: 
109:     private void assertInvalid(String label, String json) {
110:         var response = run(json);
111:         assertEquals(400, response.getStatusCode().value(), label + ": " + json);
112:         JsonNode error = body(response);
113:         assertEquals("INVALID_INPUT", error.at("/error/code").asText(), label);
114:         assertEquals("输入参数错误", error.at("/error/message").asText(), label);
115:     }
116: 
117:     private static void assertLoads(JsonNode expected, JsonNode actual, String message) {
118:         assertNotNull(actual, message);
119:         assertEquals(expected.size(), actual.size(), message);
120:         for (int i = 0; i < expected.size(); i++) {
121:             assertEquals(expected.get(i).get("busId").asText(), actual.get(i).get("busId").asText(), message);
122:             assertEquals(expected.get(i).get("pMw").asDouble(), actual.get(i).get("pMw").asDouble(), 0.0, message);
123:             assertEquals(expected.get(i).get("qMvar").asDouble(), actual.get(i).get("qMvar").asDouble(), 0.0, message);
124:         }
125:     }
126: 
127:     @Test
128:     void threeBusLoadsAreValidatedForwardedAndReturnedWithoutLoadFactor() throws Exception {
129:         var response = run(DEFAULT_THREE);
130: 
131:         assertEquals(200, response.getStatusCode().value(), String.valueOf(body(response)));
132:         JsonNode publicBody = body(response);
133:         assertEquals(0, publicBody.size() - List.of("runId", "caseId", "loads", "converged", "buses", "lines").stream()
134:                 .filter(publicBody::has).count());
135:         assertEquals(THREE, publicBody.get("caseId").asText());
136:         assertFalse(publicBody.has("loadFactor"));
137:         assertTrue(publicBody.get("converged").booleanValue());
138:         assertEquals(3, publicBody.get("buses").size());
139:         assertEquals(2, publicBody.get("lines").size());
140:         assertEquals("BUS-A", publicBody.at("/loads/0/busId").asText());
141:         assertEquals(1.0, publicBody.at("/loads/0/pMw").asDouble());
142:         assertEquals(0.3, publicBody.at("/loads/0/qMvar").asDouble());
143:         assertEquals("BUS-B", publicBody.at("/loads/1/busId").asText());
144: 
145:         JsonNode internal = mapper.readTree(sentBody.get());
146:         assertEquals(2, internal.size());
147:         assertEquals(THREE, internal.get("caseId").asText());
148:         assertFalse(internal.has("loadFactor"));
149:         assertEquals(2, internal.get("loads").size());
150:         for (String forbidden : List.of("runId", "tenantId", "userId", "token", "endpoint")) {
151:             assertFalse(internal.has(forbidden));
152:         }
153: 
154:         assertEquals(1, calls);
155:         assertEquals(1, dao.all().size());
156:         SimulationHistoryRecord saved = dao.all().get(0);
157:         assertEquals(THREE, saved.caseId());
158:         assertNull(saved.loadFactor());
159:         assertEquals(SimulationRunStatus.SUCCESS, saved.status());

(Showing lines 100-159 of 321. Use offset=160 to continue.)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_00_rU8NFWuCywmDFKr7k27S8819`

```text
{
  "description": "Check timeout coverage in client and controller tests",
  "command": "cd app/deliverable/core/src/application/src/test/java/com/sconnect/server && grep -n \"void \\|Timeout\\|timeout\\|504\\|502\" service/simulation/SimulationClientTest.java controller/SimulationControllerTest.java | grep -i \"timeout\\|504\\|502\\|void \" | head -40"
}
```

### 实际结果 · `bash` · `call_00_rU8NFWuCywmDFKr7k27S8819`

```text
service/simulation/SimulationClientTest.java:11:import java.net.http.HttpTimeoutException;
service/simulation/SimulationClientTest.java:27:    void setUp() throws Exception {
service/simulation/SimulationClientTest.java:53:    void tearDown() {
service/simulation/SimulationClientTest.java:58:    void preservesEveryHttpStatusAndBodyInsteadOfCollapsingNon200Results() throws Exception {
service/simulation/SimulationClientTest.java:71:    void identifiesTimeoutSeparatelyFromOtherIoFailures() throws Exception {
service/simulation/SimulationClientTest.java:73:        assertThrows(HttpTimeoutException.class, () -> client(1000, 100).run("{}"));
service/simulation/SimulationClientTest.java:87:    void totalTimeoutIncludesTheWholeResponseBodyRead() throws Exception {
service/simulation/SimulationClientTest.java:109:        assertThrows(HttpTimeoutException.class, () -> slowBodyClient.run("{}"));
service/simulation/SimulationClientTest.java:111:        assertTrue(elapsedMs < 450, "request timeout waited for the delayed body: " + elapsedMs + " ms");
service/simulation/SimulationClientTest.java:112:        System.out.println("PASS total response timeout returned in " + elapsedMs + " ms");
controller/SimulationControllerTest.java:34:import java.net.http.HttpConnectTimeoutException;
controller/SimulationControllerTest.java:35:import java.net.http.HttpTimeoutException;
controller/SimulationControllerTest.java:76:    void setup() throws Exception {
controller/SimulationControllerTest.java:120:    void stop() {
controller/SimulationControllerTest.java:147:    private void assertError(ResponseEntity<?> actual, int expectedStatus, String expectedCode, String expectedMessage) {
controller/SimulationControllerTest.java:166:    void methodSecurityAllowsOnlyTenantBoundEngineerBeforeDispatch() {
controller/SimulationControllerTest.java:191:    void fixedCaseReturnsPublicShapeDistinctRunIdsAndDefaultLoadFactor() {
controller/SimulationControllerTest.java:216:    void loadFactorDefaultsAndInclusiveBoundsAreAcceptedAndForwarded() throws Exception {
controller/SimulationControllerTest.java:230:    void requestAcceptsOnlyKnownObjectAndValidLoadFactor() {
controller/SimulationControllerTest.java:266:    void enforcesExactly4096RequestBytes() {
controller/SimulationControllerTest.java:282:    void acceptsOnlyApplicationJsonMediaType() {
controller/SimulationControllerTest.java:296:    void mapsEveryConfirmedDownstreamBusinessStatusWithoutLeakingDiagnostics() {
controller/SimulationControllerTest.java:302:        assertMapped(500, errorBody("INTERNAL_ERROR"), 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败", SimulationRunStatus.SIMULATION_BAD_RESPONSE);
controller/SimulationControllerTest.java:312:                    502, "SIMULATION_BAD_RESPONSE", "仿真计算失败", SimulationRunStatus.SIMULATION_BAD_RESPONSE);
controller/SimulationControllerTest.java:316:    private void assertMapped(int downstreamStatus, String downstreamBody,
controller/SimulationControllerTest.java:331:    void rejectsEveryInvalidHttp200ShapeAsBadResponse() {
controller/SimulationControllerTest.java:363:            assertEquals(502, actual.getStatusCode().value(), invalidResponse);
controller/SimulationControllerTest.java:364:            assertError(actual, 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
controller/SimulationControllerTest.java:373:    void acceptedSuccessAndFailureAreRecordedWithTrustedIdentityAndTime() {
controller/SimulationControllerTest.java:402:    void requestTimeoutMapsTo504AndInterruptedRequestRestoresTheInterruptFlag() {
controller/SimulationControllerTest.java:405:        assertError(timedOut, 504, "SIMULATION_TIMEOUT", "请求超时");
controller/SimulationControllerTest.java:418:    void delayedResponseBodyStillHonorsTheTotalRequestTimeout() {
controller/SimulationControllerTest.java:424:        System.out.println("PASS total response timeout returned in " + elapsedMs + " ms");
controller/SimulationControllerTest.java:425:        assertError(actual, 504, "SIMULATION_TIMEOUT", "请求超时");
controller/SimulationControllerTest.java:430:    void historyStorageFailureIsReturnedToTheCallerInsteadOfFakingSuccessOrRetryingTheRun() {
controller/SimulationControllerTest.java:433:            public void save(SimulationHistoryRecord record) {
controller/SimulationControllerTest.java:459:    void downstreamFailureLogCategoriesStaySeparateWithoutChangingPublicMapping() throws Exception {
controller/SimulationControllerTest.java:460:        assertEquals("CONNECT_TIMEOUT", SimulationController.failureType(new HttpConnectTimeoutException("connect")));
controller/SimulationControllerTest.java:461:        assertEquals("REQUEST_TIMEOUT", SimulationController.failureType(new HttpTimeoutException("request")));
```

## 工具调用 · `bash`

调用 ID：`call_00_cFuyyfQAoytafqIzTj4L9955`

```text
{
  "description": "Check dsh tester raw output content",
  "command": "cd records/sprint-3/B3/20261219-sprint3 && cat dsh/tester/module-tests.stdout.txt; echo \"---\"; wc -c dsh/tester/module-tests.stderr.txt"
}
```

### 实际结果 · `bash` · `call_00_cFuyyfQAoytafqIzTj4L9955`

```text
[INFO] Scanning for projects...
[INFO] ------------------------------------------------------------------------
[INFO] Detecting the operating system and CPU architecture
[INFO] ------------------------------------------------------------------------
[INFO] os.detected.name: osx
[INFO] os.detected.arch: aarch_64
[INFO] os.detected.bitness: 64
[INFO] os.detected.version: 26.7
[INFO] os.detected.version.major: 26
[INFO] os.detected.version.minor: 7
[INFO] os.detected.classifier: osx-aarch_64
[INFO] 
[INFO] ----------------------< com.sconnect:application >----------------------
[INFO] Building SConnect Server Application 4.4.3-SNAPSHOT
[INFO]   from pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
[INFO] 
[INFO] --- git-commit-id:5.0.0:revision (get-the-git-infos) @ application ---
[INFO] 
[INFO] --- protobuf:0.6.1:compile (default) @ application ---
[INFO] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/proto does not exist. Review the configuration or consider disabling the plugin.
[INFO] 
[INFO] --- protobuf:0.6.1:compile-custom (default) @ application ---
[INFO] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/proto does not exist. Review the configuration or consider disabling the plugin.
[INFO] 
[INFO] --- build-helper:1.12:add-source (add-source) @ application ---
[INFO] Source directory: /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/target/generated-sources added.
[INFO] 
[INFO] --- spring-boot:3.5.15:build-info (build-info) @ application ---
[INFO] 
[INFO] --- resources:3.2.0:resources (default-resources) @ application ---
[INFO] Using 'UTF-8' encoding to copy filtered resources.
[INFO] Using 'UTF-8' encoding to copy filtered properties files.
[INFO] Copying 1 resource
[INFO] Copying 6 resources
[INFO] 
[INFO] --- compiler:3.11.0:compile (default-compile) @ application ---
[INFO] Changes detected - recompiling the module! :source
[INFO] Compiling 1368 source files with javac [debug release 25] to target/classes
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/values/IncrementValueStrategyDefinition.java:[9,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/subscription/ScAbstractEntityQuerySubCtx.java:[57,43] Not generating setRefreshTask(): A method with that name already exists
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/values/DecrementValueStrategyDefinition.java:[9,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/solution/SolutionInstallResponse.java:[15,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/definition/TenantDefinition.java:[12,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/definition/SchedulerEventDefinition.java:[12,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/report/LocalScReportCtxProvider.java:[46,5] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/definition/CustomerDefinition.java:[15,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/definition/DeviceDefinition.java:[12,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/definition/DashboardDefinition.java:[11,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/definition/AssetDefinition.java:[11,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/definition/UserDefinition.java:[11,1] Generating equals/hashCode implementation but without a call to superclass, even though this class does not extend java.lang.Object. If this is intentional, add '@EqualsAndHashCode(callSuper=false)' to your type.
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/BaseController.java:[658,79] 未经检查的转换
  需要: jakarta.validation.ConstraintViolation<java.lang.Object>
  找到:    jakarta.validation.ConstraintViolation
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/BaseController.java:[1429,52] 未经检查的转换
  需要: I
  找到:    com.sconnect.server.common.data.id.EntityId
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/action/EntityActionService.java:[204,84] 未经检查的转换
  需要: com.sconnect.server.common.data.id.HasId<? extends com.sconnect.server.common.data.id.EntityId>
  找到:    com.sconnect.server.common.data.HasName
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/entitiy/AbstractScEntityService.java:[94,52] 未经检查的转换
  需要: I
  找到:    com.sconnect.server.common.data.id.EntityId
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/ie/importing/impl/BaseEntityImportService.java:[321,25] com.sconnect.rule.engine.api.AttributesSaveRequest.Builder中的scope(java.lang.String)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/processing/ScRuleEngineProcessingStrategyFactory.java:[115,113] com.sconnect.server.common.util.ProtoUtils 中的 fromScMsgProto(java.lang.String,com.sconnect.server.gen.transport.TransportProtos.ToRuleEngineMsg,com.sconnect.server.common.msg.queue.ScMsgCallback) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/processing/ScRuleEngineProcessingStrategyFactory.java:[154,112] com.sconnect.server.common.util.ProtoUtils 中的 fromScMsgProto(java.lang.String,com.sconnect.server.gen.transport.TransportProtos.ToRuleEngineMsg,com.sconnect.server.common.msg.queue.ScMsgCallback) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/processing/ScRuleEngineProcessingStrategyFactory.java:[157,114] com.sconnect.server.common.util.ProtoUtils 中的 fromScMsgProto(java.lang.String,com.sconnect.server.gen.transport.TransportProtos.ToRuleEngineMsg,com.sconnect.server.common.msg.queue.ScMsgCallback) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:[333,53] 对作为原始类型io.swagger.v3.oas.models.media.Schema的成员的setProperties(java.util.Map<java.lang.String,io.swagger.v3.oas.models.media.Schema>)的调用未经过检查
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:[369,23] 对作为原始类型io.swagger.v3.oas.models.media.Schema的成员的_enum(java.util.List<T>)的调用未经过检查
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:[469,50] 对作为原始类型java.util.Collection的成员的removeIf(java.util.function.Predicate<? super E>)的调用未经过检查
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:[482,61] 未经检查的转换
  需要: java.util.List<io.swagger.v3.oas.models.media.Schema>
  找到:    java.util.List
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:[492,77] 对作为原始类型java.util.Set的成员的containsAll(java.util.Collection<?>)的调用未经过检查
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:[494,84] 对作为原始类型java.util.Set的成员的containsAll(java.util.Collection<?>)的调用未经过检查
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:[518,61] 未经检查的转换
  需要: java.util.List<io.swagger.v3.oas.models.media.Schema>
  找到:    java.util.List
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:[836,29] 方法调用未经过检查: 将类 com.sconnect.server.config.SwaggerConfiguration中的方法 errorResponse应用到给定的类型
  需要: java.lang.String,java.util.Map<java.lang.String,io.swagger.v3.oas.models.examples.Example>,io.swagger.v3.oas.models.media.Schema<? extends com.sconnect.server.exception.SconnectErrorResponse>
  找到:    java.lang.String,java.util.Map<java.lang.String,io.swagger.v3.oas.models.examples.Example>,io.swagger.v3.oas.models.media.Schema
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/config/SwaggerConfiguration.java:[836,53] 未经检查的转换
  需要: io.swagger.v3.oas.models.media.Schema<? extends com.sconnect.server.exception.SconnectErrorResponse>
  找到:    io.swagger.v3.oas.models.media.Schema
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/security/auth/jwt/SkipPathRequestMatcher.java:[22,62] org.springframework.security.web.util.matcher 中的 org.springframework.security.web.util.matcher.AntPathRequestMatcher 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/security/auth/jwt/SkipPathRequestMatcher.java:[23,68] org.springframework.security.web.util.matcher 中的 org.springframework.security.web.util.matcher.AntPathRequestMatcher 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[563,23] com.sconnect.server.gen.transport.TransportProtos.LocalSubscriptionServiceMsgProto中的hasSubUpdate()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[563,45] com.sconnect.server.gen.transport.TransportProtos.LocalSubscriptionServiceMsgProto中的hasAlarmSubUpdate()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[563,72] com.sconnect.server.gen.transport.TransportProtos.LocalSubscriptionServiceMsgProto中的hasNotificationsSubUpdate()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[590,24] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[596,24] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[607,23] com.sconnect.server.gen.transport.TransportProtos.SubscriptionMgrMsgProto中的hasTelemetrySub()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[610,23] com.sconnect.server.gen.transport.TransportProtos.SubscriptionMgrMsgProto中的hasAlarmSub()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[613,23] com.sconnect.server.gen.transport.TransportProtos.SubscriptionMgrMsgProto中的hasNotificationsSub()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[616,23] com.sconnect.server.gen.transport.TransportProtos.SubscriptionMgrMsgProto中的hasNotificationsCountSub()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/queue/DefaultScCoreConsumerService.java:[619,23] com.sconnect.server.gen.transport.TransportProtos.SubscriptionMgrMsgProto中的hasSubClose()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[138,26] com.sconnect.server.gen.edge.v1.UplinkMsg中的getRuleChainMetadataRequestMsgCount()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[139,89] com.sconnect.server.gen.edge.v1.UplinkMsg中的getRuleChainMetadataRequestMsgList()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[139,22] com.sconnect.server.gen.edge.v1中的com.sconnect.server.gen.edge.v1.RuleChainMetadataRequestMsg已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[140,60] com.sconnect.server.service.edge.rpc.sync.EdgeRequestsService 中的 processRuleChainMetadataRequestMsg(com.sconnect.server.common.data.id.TenantId,com.sconnect.server.common.data.edge.Edge,com.sconnect.server.gen.edge.v1.RuleChainMetadataRequestMsg) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[158,26] com.sconnect.server.gen.edge.v1.UplinkMsg中的getUserCredentialsRequestMsgCount()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[159,85] com.sconnect.server.gen.edge.v1.UplinkMsg中的getUserCredentialsRequestMsgList()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[159,22] com.sconnect.server.gen.edge.v1中的com.sconnect.server.gen.edge.v1.UserCredentialsRequestMsg已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[160,60] com.sconnect.server.service.edge.rpc.sync.EdgeRequestsService 中的 processUserCredentialsRequestMsg(com.sconnect.server.common.data.id.TenantId,com.sconnect.server.common.data.edge.Edge,com.sconnect.server.gen.edge.v1.UserCredentialsRequestMsg) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[163,26] com.sconnect.server.gen.edge.v1.UplinkMsg中的getDeviceCredentialsRequestMsgCount()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[164,89] com.sconnect.server.gen.edge.v1.UplinkMsg中的getDeviceCredentialsRequestMsgList()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[164,22] com.sconnect.server.gen.edge.v1中的com.sconnect.server.gen.edge.v1.DeviceCredentialsRequestMsg已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[165,60] com.sconnect.server.service.edge.rpc.sync.EdgeRequestsService 中的 processDeviceCredentialsRequestMsg(com.sconnect.server.common.data.id.TenantId,com.sconnect.server.common.data.edge.Edge,com.sconnect.server.gen.edge.v1.DeviceCredentialsRequestMsg) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[173,26] com.sconnect.server.gen.edge.v1.UplinkMsg中的getWidgetBundleTypesRequestMsgCount()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[174,89] com.sconnect.server.gen.edge.v1.UplinkMsg中的getWidgetBundleTypesRequestMsgList()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[174,22] com.sconnect.server.gen.edge.v1中的com.sconnect.server.gen.edge.v1.WidgetBundleTypesRequestMsg已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[175,60] com.sconnect.server.service.edge.rpc.sync.EdgeRequestsService 中的 processWidgetBundleTypesRequestMsg(com.sconnect.server.common.data.id.TenantId,com.sconnect.server.common.data.edge.Edge,com.sconnect.server.gen.edge.v1.WidgetBundleTypesRequestMsg) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[178,26] com.sconnect.server.gen.edge.v1.UplinkMsg中的getEntityViewsRequestMsgCount()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[179,76] com.sconnect.server.gen.edge.v1.UplinkMsg中的getEntityViewsRequestMsgList()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[179,22] com.sconnect.server.gen.edge.v1中的com.sconnect.server.gen.edge.v1.EntityViewsRequestMsg已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/edge/rpc/EdgeUplinkMessageDispatcher.java:[180,60] com.sconnect.server.service.edge.rpc.sync.EdgeRequestsService 中的 processEntityViewsRequestMsg(com.sconnect.server.common.data.id.TenantId,com.sconnect.server.common.data.edge.Edge,com.sconnect.server.gen.edge.v1.EntityViewsRequestMsg) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/script/RuleNodeJsScriptEngine.java:[153,17] com.sconnect.server.common.msg.ScMsg.ScMsgBuilder中的type(java.lang.String)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/plugin/ScWebSocketHandler.java:[163,63] com.sconnect.server.service.ws.telemetry.cmd中的com.sconnect.server.service.ws.telemetry.cmd.TelemetryCmdsWrapper已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/plugin/ScWebSocketHandler.java:[166,63] com.sconnect.server.service.ws.notification.cmd中的com.sconnect.server.service.ws.notification.cmd.NotificationCmdsWrapper已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/actors/ruleChain/DefaultScContext.java:[499,18] com.sconnect.rule.engine.api.ScContext 中的 alarmActionMsg(com.sconnect.server.common.data.alarm.Alarm,com.sconnect.server.common.data.id.RuleNodeId,java.lang.String) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/actors/ruleChain/DefaultScContext.java:[422,18] com.sconnect.rule.engine.api.ScContext 中的 transformMsg(com.sconnect.server.common.msg.ScMsg,java.lang.String,com.sconnect.server.common.data.id.EntityId,com.sconnect.server.common.msg.ScMsgMetaData,java.lang.String) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/

[...]

r.service.sync.ie.EntitiesExportImportService中的方法 importEntity应用到给定的类型
  需要: com.sconnect.server.service.sync.versioncontrol.data.EntitiesImportCtx,com.sconnect.server.common.data.sync.ie.EntityExportData<E>
  找到:    com.sconnect.server.service.sync.versioncontrol.data.EntitiesImportCtx,com.sconnect.server.common.data.sync.ie.EntityExportData
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/versioncontrol/DefaultEntitiesVersionControlService.java:[453,88] 未经检查的转换
  需要: com.sconnect.server.common.data.sync.ie.EntityExportData<E>
  找到:    com.sconnect.server.common.data.sync.ie.EntityExportData
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/versioncontrol/DefaultEntitiesVersionControlService.java:[473,86] 方法调用未经过检查: 将接口 com.sconnect.server.service.sync.ie.EntitiesExportImportService中的方法 importEntity应用到给定的类型
  需要: com.sconnect.server.service.sync.versioncontrol.data.EntitiesImportCtx,com.sconnect.server.common.data.sync.ie.EntityExportData<E>
  找到:    com.sconnect.server.service.sync.versioncontrol.data.EntitiesImportCtx,com.sconnect.server.common.data.sync.ie.EntityExportData
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/versioncontrol/DefaultEntitiesVersionControlService.java:[473,92] 未经检查的转换
  需要: com.sconnect.server.common.data.sync.ie.EntityExportData<E>
  找到:    com.sconnect.server.common.data.sync.ie.EntityExportData
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/versioncontrol/data/EntityTypeExportCtx.java:[40,37] org.apache.commons.lang3.ObjectUtils中的<T>defaultIfNull(T,T)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java:[253,61] com.sconnect.server.dao.settings.AdminSettingsService中的findAdminSettingsByKey(com.sconnect.server.common.data.id.TenantId,java.lang.String)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/security/system/DefaultSystemSecurityService.java:[378,50] org.apache.commons.lang3.StringUtils中的startsWithAny(java.lang.CharSequence,java.lang.CharSequence...)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/notification/DefaultNotificationCenter.java:[367,45] 对作为原始类型com.sconnect.server.service.notification.channels.NotificationChannel的成员的sendNotification(R,T,com.sconnect.server.service.notification.NotificationProcessingContext)的调用未经过检查
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/script/RuleNodeScExpressionScriptEngine.java:[175,17] com.sconnect.server.common.msg.ScMsg.ScMsgBuilder中的type(java.lang.String)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/CustomerController.java:[202,23] com.sconnect.server.controller.BaseController中的handleException(java.lang.Exception)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/integration/DefaultScCoreIntegrationApiService.java:[215,20] com.sconnect.server.gen.integration.ToCoreIntegrationMsg中的hasDeviceUplinkProto()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/integration/DefaultScCoreIntegrationApiService.java:[216,78] com.sconnect.server.gen.integration.ToCoreIntegrationMsg中的getDeviceUplinkProto()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/integration/DefaultScCoreIntegrationApiService.java:[217,27] com.sconnect.server.gen.integration.ToCoreIntegrationMsg中的hasAssetUplinkProto()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/integration/DefaultScCoreIntegrationApiService.java:[218,78] com.sconnect.server.gen.integration.ToCoreIntegrationMsg中的getAssetUplinkProto()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/integration/DefaultScCoreIntegrationApiService.java:[219,27] com.sconnect.server.gen.integration.ToCoreIntegrationMsg中的hasEntityViewDataProto()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/integration/DefaultScCoreIntegrationApiService.java:[220,78] com.sconnect.server.gen.integration.ToCoreIntegrationMsg中的getEntityViewDataProto()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/DeviceController.java:[198,31] com.sconnect.server.controller.BaseController中的handleException(java.lang.Exception)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/DeviceController.java:[614,74] com.sconnect.server.dao.device.DeviceService 中的 findDeviceTypesByTenantId(com.sconnect.server.common.data.id.TenantId) 已过时, 且标记为待删除
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/ie/importing/csv/AbstractBulkImportService.java:[107,124] 未经检查的转换
  需要: E
  找到:    capture#1, 共 ? extends com.sconnect.server.common.data.id.HasId
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/RuleChainController.java:[374,21] com.sconnect.server.common.msg.ScMsg.ScMsgBuilder中的type(java.lang.String)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/ie/exporting/DefaultExportableEntitiesService.java:[53,89] 未经检查的转换
  需要: com.sconnect.server.dao.ExportableEntityDao<I,E>
  找到:    com.sconnect.server.dao.Dao<E>
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/ie/exporting/DefaultExportableEntitiesService.java:[91,89] 未经检查的转换
  需要: com.sconnect.server.dao.ExportableEntityDao<I,E>
  找到:    com.sconnect.server.dao.Dao<E>
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/ie/exporting/DefaultExportableEntitiesService.java:[144,105] 未经检查的转换
  需要: com.sconnect.server.dao.ExportableCustomerEntityDao<E,I>
  找到:    com.sconnect.server.dao.Dao<E>
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/sync/ie/exporting/DefaultExportableEntitiesService.java:[171,48] 未经检查的转换
  需要: com.sconnect.server.dao.ExportableEntityDao<I,E>
  找到:    com.sconnect.server.dao.Dao<E>
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AgentController.java:[293,31] com.sconnect.server.controller.BaseController中的handleException(java.lang.Exception)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/solutions/data/values/IncDecTelemetryGenerator.java:[24,62] 未经检查的转换
  需要: T
  找到:    com.sconnect.server.service.solutions.data.values.ValueStrategyDefinition
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/system/DefaultSystemInfoService.java:[149,59] com.sconnect.server.dao.settings.AdminSettingsService中的findAdminSettingsByKey(com.sconnect.server.common.data.id.TenantId,java.lang.String)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/system/DefaultSystemInfoService.java:[160,59] com.sconnect.server.dao.settings.AdminSettingsService中的findAdminSettingsByKey(com.sconnect.server.common.data.id.TenantId,java.lang.String)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/agent/compose/ComposeAgentAppCreator.java:[133,56] com.fasterxml.jackson.databind.JsonNode中的fields()已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AdminController.java:[133,62] com.sconnect.server.dao.settings.AdminSettingsService中的findAdminSettingsByKey(com.sconnect.server.common.data.id.TenantId,java.lang.String)已过时
[INFO] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AdminController.java: 某些输入文件还使用或覆盖了已过时的 API。
[INFO] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/entitiy/alarm/DefaultScAlarmService.java: 某些输入文件额外使用或覆盖了标记为待删除的已过时 API。
[INFO] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/security/permission/CustomerUserPermissions.java: 某些输入文件还使用了未经检查或不安全的操作。
[INFO] 
[INFO] --- protobuf:0.6.1:test-compile (default) @ application ---
[INFO] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/proto does not exist. Review the configuration or consider disabling the plugin.
[INFO] 
[INFO] --- resources:3.2.0:testResources (default-testResources) @ application ---
[INFO] Using 'UTF-8' encoding to copy filtered resources.
[INFO] Using 'UTF-8' encoding to copy filtered properties files.
[INFO] Copying 45 resources
[INFO] 
[INFO] --- compiler:3.11.0:testCompile (default-testCompile) @ application ---
[INFO] Changes detected - recompiling the module! :dependency
[INFO] Compiling 14 source files with javac [debug release 25] to target/test-classes
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/BaseControllerExceptionMappingTest.java:[22,57] com.sconnect.server.controller.BaseController中的handleException(java.lang.Exception)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/BaseControllerExceptionMappingTest.java:[28,65] com.sconnect.server.controller.BaseController中的handleException(java.lang.Exception)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[52,49] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[53,38] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[54,38] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[57,17] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[121,74] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[122,74] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[126,41] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[128,45] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[130,45] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[132,45] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[WARNING] /Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationHistoryServiceTest.java:[140,54] com.sconnect.server.common.data.id.TenantId中的TenantId(java.util.UUID)已过时
[INFO] 
[INFO] --- surefire:3.5.4:test (default-test) @ application ---
[INFO] Using auto detected provider org.apache.maven.surefire.junitplatform.JUnitPlatformProvider
[INFO] 
[INFO] -------------------------------------------------------
[INFO]  T E S T S
[INFO] -------------------------------------------------------
[INFO] Running com.sconnect.server.controller.SimulationMulticaseControllerTest
15:35:05,847 |-INFO in ch.qos.logback.classic.LoggerContext[default] - Found logback-core version 1.5.38
15:35:05,849 |-INFO in ch.qos.logback.classic.util.ContextInitializer@3ef41c66 - Here is a list of configurators discovered as a service, by rank: 
15:35:05,849 |-INFO in ch.qos.logback.classic.util.ContextInitializer@3ef41c66 -   org.springframework.boot.logging.logback.RootLogLevelConfigurator
15:35:05,849 |-INFO in ch.qos.logback.classic.util.ContextInitializer@3ef41c66 - They will be invoked in order until ExecutionStatus.DO_NOT_INVOKE_NEXT_IF_ANY is returned.
15:35:05,850 |-INFO in ch.qos.logback.classic.util.ContextInitializer@3ef41c66 - Constructed configurator of type class org.springframework.boot.logging.logback.RootLogLevelConfigurator
15:35:05,851 |-INFO in ch.qos.logback.classic.util.ContextInitializer@3ef41c66 - org.springframework.boot.logging.logback.RootLogLevelConfigurator.configure() call lasted 0 milliseconds. ExecutionStatus=INVOKE_NEXT_IF_ANY
15:35:05,851 |-INFO in ch.qos.logback.classic.util.ContextInitializer@3ef41c66 - Trying to configure with ch.qos.logback.classic.util.DefaultJoranConfigurator
15:35:05,851 |-INFO in ch.qos.logback.classic.util.ContextInitializer@3ef41c66 - Constructed configurator of type class ch.qos.logback.classic.util.DefaultJoranConfigurator
15:35:05,851 |-INFO in ch.qos.logback.classic.LoggerContext[default] - Found resource [logback-test.xml] at [file:/Users/chellyma/Documents/%e5%ad%a6%e4%b9%a0/%e5%a4%a7%e4%b8%89%e5%ad%a6%e4%b9%a0/%e5%a4%a7%e4%b8%89%e4%b8%8a/%e8%bd%af%e4%bb%b6%e6%b5%8b%e8%af%95%e4%b8%8e%e8%b4%a8%e9%87%8f%e4%bf%9d%e8%af%81/SE-Testing-Lab/app/deliverable/core/src/application/target/test-classes/logback-test.xml]
15:35:05,851 |-WARN in ch.qos.logback.classic.util.DefaultJoranConfigurator@6b739528 - Resource [logback-test.xml] occurs multiple times on the classpath.
15:35:05,851 |-WARN in ch.qos.logback.classic.util.DefaultJoranConfigurator@6b739528 - Resource [logback-test.xml] occurs at [file:/Users/chellyma/Documents/%e5%ad%a6%e4%b9%a0/%e5%a4%a7%e4%b8%89%e5%ad%a6%e4%b9%a0/%e5%a4%a7%e4%b8%89%e4%b8%8a/%e8%bd%af%e4%bb%b6%e6%b5%8b%e8%af%95%e4%b8%8e%e8%b4%a8%e9%87%8f%e4%bf%9d%e8%af%81/SE-Testing-Lab/app/deliverable/core/src/application/target/test-classes/logback-test.xml]
15:35:05,851 |-WARN in ch.qos.logback.classic.util.DefaultJoranConfigurator@6b739528 - Resource [logback-test.xml] occurs at [jar:file:/Users/chellyma/.m2/repository/com/sconnect/dao/4.4.3-SNAPSHOT/dao-4.4.3-SNAPSHOT-tests.jar!/logback-test.xml]
15:35:05,904 |-INFO in ch.qos.logback.classic.model.processor.ConfigurationModelHandlerFull - Scan attribute not set or set to unrecognized value.
15:35:05,907 |-INFO in ch.qos.logback.core.model.processor.AppenderModelHandler - Processing appender named [console]
15:35:05,907 |-INFO in ch.qos.logback.core.model.processor.AppenderModelHandler - About to instantiate appender of type [ch.qos.logback.core.ConsoleAppender]
15:35:05,910 |-INFO in ch.qos.logback.core.model.processor.ImplicitModelHandler - Assuming default type [ch.qos.logback.classic.encoder.PatternLayoutEncoder] for [encoder] property
15:35:05,925 |-INFO in ch.qos.logback.core.ConsoleAppender[console] - NOTE: Writing to the console can be slow. Try to avoid logging to the 
15:35:05,925 |-INFO in ch.qos.logback.core.ConsoleAppender[console] - console in production environments, especially in high volume systems.
15:35:05,925 |-INFO in ch.qos.logback.core.ConsoleAppender[console] - See also https://logback.qos.ch/codes.html#slowConsole
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.controller.ScTestWebSocketClient] to INFO
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server] to WARN
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.springframework] to WARN
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.springframework.boot.test] to WARN
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.apache.cassandra] to WARN
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.testcontainers] to INFO
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.eclipse.leshan] to INFO
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.controller.AbstractWebTest] to INFO
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.service.script] to INFO
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.transport.lwm2m.server.downlink.DefaultLwM2mDownlinkMsgHandler] to TRACE
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.transport.lwm2m.server.uplink.DefaultLwM2mUplinkMsgHandler] to TRACE
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.transport.lwm2m.server.ota.DefaultLwM2MOtaUpdateService] to TRACE
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.transport.lwm2m.server] to INFO
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.eclipse.californium.core] to INFO
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.apache.catalina.loader.WebappClassLoaderBase] to ERROR
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.service.queue.DefaultScClusterService] to ERROR
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.thingsboard.server.service.security.auth.jwt.settings.DefaultJwtSettingsService] to ERROR
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [io.micrometer.core.instrument.binder.cache.CaffeineCacheMetrics] to ERROR
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.LoggerModelHandler - Setting level of logger [org.springframework.test.web.servlet.result] to DEBUG
15:35:05,926 |-INFO in ch.qos.logback.classic.model.processor.RootLoggerModelHandler - Setting level of ROOT logger to WARN
15:35:05,926 |-INFO in ch.qos.logback.core.model.processor.AppenderRefModelHandler - Attaching appender named [console] to Logger[ROOT]
15:35:05,927 |-INFO in ch.qos.logback.core.model.processor.DefaultProcessor@622ef26a - End of configuration.
15:35:05,927 |-INFO in ch.qos.logback.classic.joran.JoranConfigurator@41de5768 - Registering current configuration as safe fallback point
15:35:05,927 |-INFO in ch.qos.logback.classic.util.ContextInitializer@3ef41c66 - ch.qos.logback.classic.util.DefaultJoranConfigurator.configure() call lasted 76 milliseconds. ExecutionStatus=DO_NOT_INVOKE_NEXT_IF_ANY

[INFO] Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.464 s -- in com.sconnect.server.controller.SimulationMulticaseControllerTest
[INFO] Running com.sconnect.server.controller.SimulationHistoryControllerTest
[INFO] Tests run: 4, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.145 s -- in com.sconnect.server.controller.SimulationHistoryControllerTest
[INFO] Running com.sconnect.server.controller.SimulationControllerTest
2026-12-19 15:35:06,531 [main] WARN  c.s.s.c.SimulationController - Simulation run downstream failure: runId=bd5be8a1-7bf1-4e68-a3af-9cbcb0dcb3c1, failureType=REQUEST_TIMEOUT, elapsedMs=101
2026-12-19 15:35:06,533 [main] WARN  c.s.s.c.SimulationController - Simulation run downstream failure: runId=b8d08258-9675-4741-a313-c1e5dcc16df8, failureType=INTERRUPTED, elapsedMs=0
2026-12-19 15:35:07,054 [main] WARN  c.s.s.c.SimulationController - Simulation run downstream failure: runId=6a80892f-f93f-412d-981d-e2bf6f259bc9, failureType=REQUEST_TIMEOUT, elapsedMs=108
PASS total response timeout returned in 109 ms
[INFO] Tests run: 13, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1.148 s -- in com.sconnect.server.controller.SimulationControllerTest
[INFO] Running com.sconnect.server.service.simulation.SimulationHistorySchemaTest
[INFO] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.006 s -- in com.sconnect.server.service.simulation.SimulationHistorySchemaTest
[INFO] Running com.sconnect.server.service.simulation.SimulationHistoryServiceTest
[INFO] Tests run: 6, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.009 s -- in com.sconnect.server.service.simulation.SimulationHistoryServiceTest
[INFO] Running com.sconnect.server.exception.UnreadableRequestBodyHandlerTest
[INFO] Tests run: 3, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1.407 s -- in com.sconnect.server.exception.UnreadableRequestBodyHandlerTest
[INFO] 
[INFO] Results:
[INFO] 
[INFO] Tests run: 34, Failures: 0, Errors: 0, Skipped: 0
[INFO] 
[INFO] ------------------------------------------------------------------------
[INFO] BUILD SUCCESS
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  23.268 s
[INFO] Finished at: 2026-12-19T15:35:08+08:00
[INFO] ------------------------------------------------------------------------
---
     458 dsh/tester/module-tests.stderr.txt


(Omitted 1634 bytes. Full formatted result stored at: /var/folders/yp/_5z_93j131l1_ygj3gr79np80000gn/T/dsh-spill-NVBeKx/session-2c7fa887b96e/d4520c3633bc-bash.txt. Use read with offset/limit, or grep this path to search within it.)
```

## 工具调用 · `team_task_update`

调用 ID：`call_00_wM54oPjX8nXwDjUaLGd26106`

```text
{
  "task_id": "task-1",
  "expected_revision": 2,
  "action": "complete"
}
```

### 实际结果 · `team_task_update` · `call_00_wM54oPjX8nXwDjUaLGd26106`

```text
{"id":"task-1","revision":3,"subject":"R11/R12 需求范围与父证据核对","description":"只读核对 Issue #42 Sprint 3 多算例后端 R11/R12：two-bus 兼容、three-bus 输入范围/双负荷、仅转发规范字段、buses/lines 严格验证、成功失败快照、旧历史兼容、空库/升级/幂等、权限隔离。依据 docs/sprint-3-simulation.md、docs/simulation-contract-v2.md、docs/team-plan/03-backend.md、docs/backend-sprint3.md；映射相关实现与 records/sprint-3/B3/20261219-sprint3/ 父证据。指出需求级缺项、草案未知模型400与G0 404冲突、官方S1未合入边界。不编辑、不测试、不读密钥、不写文件。最终返回简洁交接：结论、缺项/风险、证据路径、未验证范围。","status":"completed","blockedBy":[],"writeScopes":[],"ready":false,"writeScopeWarnings":[],"owner":"requirements"}
```

## 助手可见结论

task-1 已 complete，未写文件、未复跑测试。

**结论**：`README.md` 实际存在（`records/sprint-3/B3/20261219-sprint3/README.md`，69 行，15:34 生成）；"目录列表未见"应是列目录时点早于生成。父证据自述模块测试 56/56、真实 HTTP 183 条、PG 空库/升级/重放通过；我仅核对，未独立复跑。

**需求映射（R11/R12 后端，8 条）**
1. two-bus 兼容：`SimulationController.java:216-232,307-324`；证据 `http-verification.txt` legacy/two-bus、`http-evidence.json`、`module-tests.txt`。
2. three-bus 输入范围/双负荷：`SimulationController.java:234-274`；证据同上拒绝项与 `red.txt`。
3. 仅转发规范字段：`SimulationController.java:174-179`；`SimulationMulticaseControllerTest.java:145-152` 断言下游仅 caseId/loads（父 HTTP 证据未抓下游请求体）。
4. buses/lines 严格验证：`SimulationController.java:307-324,347-385`；`red.txt`、模块测试，真实 HTTP 仅正常形状。
5. 成功/失败快照：`SimulationController.java:330-345`、`SimulationHistoryService.java`、`JdbcSimulationHistoryDao.java`；`stored-history.txt`、HTTP 停服/恢复。
6. 旧历史兼容：`SimulationHistoryController.java:33-41,102-110`；legacy 检查、`upgraded-schema.txt` 两旧行。
7. 空库/升级/幂等：`V4_4_3_0Migration.java`、`upgrade/lts/4.4.3.0/schema_update.sql`、`schema-entities.sql:1389-1412`、`schema-entities-idx.sql:186-190`；`fresh-schema.txt`、`upgrade-*.txt`、`database-constraints.txt`。
8. 权限隔离：两 Controller `@PreAuthorize`、DAO 同时限制 tenant+user；`http-verification.txt` A2/B1/伪造 owner；角色 403 在模块测试。

**缺项/冲突**
- 未知模型：`docs/sprint-3-simulation.md:25` 写 400，`docs/simulation-contract-v2.md:30,59` 写 404；`docs/backend-sprint3.md:25` 与 `SimulationController.java:246-251` 折中（普通未知 404，带 loads/额外字段 400），`http-verification.txt` 保留 G0 404，待组长裁定。
- 官方 S1 未合入：`docs/backend-sprint3.md:3,72`、README；`reference_service.py` 为临时参考，不记 S1 或同学4独立数值验收，T11 独立对照仅开发自测。
- `README.md:69` 引用 `dsh/README.md`，但 `dsh/` 仅 `tester/module-tests.*`，"四角色复核记录"缺失。
- 父 HTTP 证据无真实 401/403、504 超时、502 非法下游体（仅模块/mock）；T12 页面拓扑、刷新还原、换号无后端证据。
- 升级证据为临时 PG + 旧 schema 后插 fixture 行，非最终部署；均未由我复跑。
