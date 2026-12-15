# DSH 会话导出 · 需求验收映射与缺口审计

- 任务 ID：`B1-DSH-20261215`
- 主会话/子会话 ID：`b7555ec7-6b75-4c54-a1f1-38a8022b409d`
- Agent 预设：`requirements-analyst`
- 父会话：`session-9f7ef287-5d8a-4955-b7df-569872bd36d0`
- 子角色标签：需求验收映射与缺口审计
- 模型：`deepseek-flash`；推理等级：`high`
- 工作目录：`/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab`
- 来源：DSH `session.v4.jsonl.zstd`。
- 导出范围：实际用户/父 Agent 消息、助手可见正文、工具调用参数和工具实际结果。
- 已排除：模型内部 reasoning/思考、传输握手、轮询/用量事件、系统提示和凭证。

## 用户 / 父 Agent 输入

任务ID：B1-DSH-20261215（Sprint 1 后端补齐的实现后独立审计，不是新开发）。你是 requirements 角色，只读审计，不修改任何文件、不跑测试、不读密钥。

请只读：
- docs/team-plan/03-backend.md
- docs/backend-sprint1.md
- 当前未提交差异（注意本机 git 需要这样调用：`env GIT_CONFIG_COUNT=0 git status --short`、`env GIT_CONFIG_COUNT=0 git diff`，并查看相关未跟踪文件：SimulationController.java、application 下新增测试、docs/backend-sprint1.md）
- records/sprint-1/B1/20261214-completion/README.md（已知证据说明，按需核对）
- 必要时只读 docs/requirements.md / docs/team-plan/README.md 中与角色、租户、验收相关的条目，避免全仓扫描。

输出要求（中文、简洁）：
1. 不超过 8 条验收映射：每条形如「需求/验收点 → 当前实现/证据位置 → 状态（已实现/部分/缺失/待独立验证）」。覆盖角色分配与登录、租户边界、运行接口、参数、超时、错误处理。
2. 仍缺的 G0 事项或只能靠独立验证确认的事项，单列。
3. 不要复述文件全文，不写长报告；给出可核对的文件路径与行号。保留原始证据路径引用。
4. 明确声明你未改文件、未跑测试。

最终回复即交给项目经理的交接正文，请控制在 8 条映射 + 缺口清单以内。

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

Time sampled while preparing turn 1, step 1: 2026-12-15T17:26:17+08:00[Asia/Shanghai]
Browser time zone for this request: unavailable. Ask the user to clarify otherwise-unqualified dates and times.
Elapsed since the preceding model-visible message: unavailable.

## 工具调用 · `bash`

调用 ID：`call_00_v6FXuBCeJTzO8HovzQe09083`

```text
{
  "description": "查看未提交变更概览",
  "command": "env GIT_CONFIG_COUNT=0 git status --short"
}
```

### 实际结果 · `bash` · `call_00_v6FXuBCeJTzO8HovzQe09083`

```text
 M app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java
 M app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java
 M app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java
 M app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java
 M app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java
 M app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java
 M app/deliverable/webconsole/src/apps/console/src/enums/authority.ts
 M app/deliverable/webconsole/src/apps/console/src/store/auth.ts
 M app/script/test/README.md
 M app/script/test/run.sh
?? app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/UserRoleAssignmentTest.java
?? app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/
?? docs/backend-sprint1.md
?? records/sprint-1/B1/
```

## 工具调用 · `bash`

调用 ID：`call_01_ZY77jwWp8MS3gGRSjZQA2245`

```text
{
  "description": "查看相关文档与证据文件",
  "command": "ls -la docs/team-plan/03-backend.md docs/backend-sprint1.md docs/team-plan/README.md docs/requirements.md records/sprint-1/B1/20261214-completion/README.md"
}
```

### 实际结果 · `bash` · `call_01_ZY77jwWp8MS3gGRSjZQA2245`

```text
-rw-r--r--@ 1 chellyma  staff  6613 Dec 15 00:37 docs/backend-sprint1.md
-rw-r--r--@ 1 chellyma  staff   221 Dec  9 23:00 docs/requirements.md
-rw-r--r--@ 1 chellyma  staff  6713 Dec  9 23:00 docs/team-plan/03-backend.md
-rw-r--r--@ 1 chellyma  staff  1771 Dec  9 23:00 docs/team-plan/README.md
-rw-r--r--@ 1 chellyma  staff  7968 Dec 15 00:37 records/sprint-1/B1/20261214-completion/README.md
```

## 工具调用 · `read`

调用 ID：`call_00_ET_jVZb4WeRT9VtbjWWB5TE2621`

```text
{
  "file_path": "docs/team-plan/03-backend.md"
}
```

## 工具调用 · `read`

调用 ID：`call_01_ET_XrtWkLMfiaZZAqLePFOe1857`

```text
{
  "file_path": "docs/backend-sprint1.md"
}
```

## 工具调用 · `read`

调用 ID：`call_02_ET_ojeYBy4A4EIf9lV7LJDI7804`

```text
{
  "file_path": "records/sprint-1/B1/20261214-completion/README.md"
}
```

### 实际结果 · `read` · `call_00_ET_jVZb4WeRT9VtbjWWB5TE2621`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/docs/team-plan/03-backend.md</path>
<type>file</type>
<content>
1: # 同学2任务书：角色权限、核心接口与历史记录
2: 
3: ## 1. 职责与交付成果
4: 
5: 负责在SConnect core中实现仿真工程师角色、服务端权限检查、仿真调用接口、租户隔离及历史持久化。所有用户请求经core认证、校验和处理。
6: 
7: 提交成果包括角色及权限实现、接口代码、数据库迁移、模块测试、账号配置说明、接口说明、配置项和运行记录。
8: 
9: ## 2. 开发范围与现有条件
10: 
11: 主要维护app/deliverable/core/内相关controller、service、DAO、权限逻辑及迁移文件，遵循现有工程约定。
12: 
13: 角色调查入口为src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java。实际实现需覆盖用户保存、身份令牌、权限检查及前端权限信息，不限于枚举修改。
14: 
15: 计算由同学1负责，页面由同学3负责，根部署由同学5负责。生成API客户端或契约文件前，应确认现有生成流程和唯一维护人，避免手工修改后被生成流程覆盖。
16: 
17: ## 3. 启动任务：12月10日
18: 
19: 1. 调查现有角色、用户、令牌、租户上下文和权限拦截，提交涉及文件及变更方案。
20: 2. 提交仿真工程师角色的创建、分配、登录及权限方案，由组长确认。
21: 3. 提交core接口草案，与同学1、3、4核对请求、结果、状态和权限矩阵。
22: 4. 使用模拟下游服务建立客户端及权限模块测试，支持与仿真服务并行开发。
23: 
24: 角色方案须在真实账号和服务端生效。仅隐藏菜单或使用系统管理员账号不满足新增角色要求。角色链变更范围超出预期时，应及时提交影响分析。
25: 
26: ## 4. Sprint任务安排
27: 
28: |阶段|实施内容|提交成果|截止节点|
29: |---|---|---|---|
30: |Sprint 1|角色分配与登录、运行接口、内部客户端、参数及异常处理|角色和接口实现、模块测试、账号操作说明|12/12真实调用；12/14阶段提交|
31: |Sprint 2|参数扩展、历史迁移、列表与详情、租户隔离|历史模型及接口、迁移、隔离测试|12/17集成；12/19阶段提交|
32: |Sprint 3|权限兼容、迁移复验、安全及回归缺陷修复|最终后端、配置与迁移说明、测试结果|12/23完成|
33: 
34: ### 4.1 Sprint 1实施要求
35: 
36: - 支持创建或分配仿真工程师角色，并验证实际登录与运行权限。
37: - 在服务端校验身份、权限、租户和参数；用户及租户信息取自认证上下文。
38: - 通过内部客户端调用真实仿真服务，设置明确超时。
39: - 映射计算失败、服务异常和超时，不将失败转换为业务成功。
40: - 限制面向用户的错误信息，不泄露内部地址凭证或异常栈。
41: - 完成正常角色、无效身份、无权限、非法参数和下游故障测试。
42: 
43: ### 4.2 Sprint 2实施要求
44: 
45: - 接入倍率和结果对照，保证core与仿真服务的边界一致。
46: - 设计历史记录字段：运行标识、所属租户及用户、算例、输入、时间、状态、结果或错误摘要。
47: - 明确失败记录保存规则、数据大小限制、重复提交行为及时间口径。
48: - 使用工程既有迁移机制创建表和索引，提供分页列表及详情。
49: - 列表和详情均校验归属；拒绝跨租户ID访问和请求字段伪造。
50: - 验证普通账号访问、历史排序、分页、失败状态及迁移结果。
51: 
52: ### 4.3 Sprint 3实施要求
53: 
54: - 修复功能、安全和故障测试发现的问题，验证上一轮数据升级。
55: - 回归既有管理员登录及受角色变更影响的用户流程。
56: - 配合同学5完成空环境及升级环境复现，提交配置、错误定义和限制说明。
57: 
58: ## 5. 接口与权限材料
59: 
60: core接口说明须包含路径、方法、输入、输出、状态及错误码、权限、分页、请求限制和超时。第一轮提交正常及拒绝样例，第二轮补充历史列表和详情。
61: 
62: 权限矩阵须明确角色分配者、运行者及历史查询者。管理员是否具有运行权限或跨用户查询权限须单独确认。前端显示和服务端鉴权使用一致定义。
63: 
64: 账号和租户测试须使用真实身份令牌；仅模拟role字符串不足以证明完整权限链有效。令牌和密码不得进入公开记录。
65: 
66: ## 6. PR安排与依赖
67: 
68: |PR代号|提交内容|前置条件|并行安排|
69: |---|---|---|---|
70: |B1-a|角色、权限链及测试|组长确认角色方案及G0权限矩阵|可与服务、页面及原版测试并行|
71: |B1-b|运行接口、内部客户端、参数及异常处理|G0；真实验收需S1服务|模块测试可先使用模拟下游|
72: |B2-a|历史迁移、DAO、service及模块测试|第二轮历史定义|页面按共同定义开发|
73: |B2-b|参数、历史接口及隔离测试|B2-a及真实参数服务|同学4提前编写系统用例|
74: |B3|缺陷修复、兼容测试及最终说明|候选版本与缺陷单|按问题分别提交|
75: 
76: 紧密关联且能够共同测试的改动可合并提交。前置PR未合并时须注明分支关系。全部PR由组长审核。
77: 
78: ## 7. 验证要求
79: 
80: 本成员负责模块测试，同学4负责独立系统验证，同学5负责非功能安全报告。允许引用相同证据，但须保持用例、版本和结论一致。
81: 
82: 最低验证范围：
83: 
84: 1. 仿真工程师可登录并运行，无效令牌及未登录请求被拒绝。
85: 2. 普通账号直接调用运行及历史接口被拒绝。
86: 3. 正常与边界参数处理一致，下游故障和超时返回约定错误。
87: 4. 两个租户分别生成数据，列表、详情及伪造字段均不能导致跨租户访问。
88: 5. 历史输入、时间、状态和结果对应，排序与分页符合定义。
89: 6. 既有登录及相关用户流程可用，迁移在空环境和上一轮环境验证。
90: 
91: PR写明实际模块测试命令、环境和结果。deploy/environment.ps1 build默认跳过测试，构建成功不得计为测试通过。运行中的core来自Linux卷，宿主源码变更后按deploy指南执行stop、sync、build、up，再进行系统验证。
92: 
93: ## 8. 提交与协作要求
94: 
95: 向同学3提供接口和账号角色准备步骤；向同学4提供权限矩阵、测试数据准备与迁移状态；向同学5提供配置键、内部网络要求及迁移步骤。组长接收阶段结论、PR和证据链接。
96: 
97: 验收条件：
98: 
99: - 角色在真实身份链及服务端生效，既有角色保持兼容。
100: - core实际调用仿真服务，无前端访问内部服务的旁路。
101: - 参数、异常、权限和租户隔离测试完成。
102: - 数据库变更可通过正式迁移复现，无遗漏手工SQL。
103: - 配置、接口和操作说明完整，原始记录与实际提交一致。
104: - 无未经协调的锁文件或生成文件变更，无凭证泄露及原始资料修改。

(End of file - total 104 lines)
</content>
```

### 实际结果 · `read` · `call_01_ET_XrtWkLMfiaZZAqLePFOe1857`

````text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/docs/backend-sprint1.md</path>
<type>file</type>
<content>
1: # Sprint 1 后端接口与账号说明
2: 
3: 本文记录同学 2 在 Sprint 1 实现的固定算例运行接口、角色权限和内部仿真调用。权限矩阵、错误响应体及字段仍属于本地候选约定，最终以组长确认的 G0 为准；同学 1 的临时内部契约为 `POST /simulate`、只接受 `caseId`、以 HTTP 422 表示未收敛。
4: 
5: ## 角色与租户边界
6: 
7: | 操作 | SYS_ADMIN | 本租户 TENANT_ADMIN | CUSTOMER_USER | SIMULATION_ENGINEER |
8: |---|---:|---:|---:|---:|
9: | 创建并激活仿真工程师 | 否 | 是 | 否 | 否 |
10: | 调用固定算例 | 否 | 否 | 否 | 是 |
11: | 使用自己的会话读取 `/api/auth/user`、注销 | 不适用 | 是 | 是 | 是 |
12: | 读取运行历史 | 第二阶段定义 | 第二阶段定义 | 第二阶段定义 | 第二阶段定义 |
13: 
14: 当前候选方案是租户管理员只为本租户创建工程师，系统管理员、其他租户管理员、普通客户及工程师本人不能分配该角色。工程师必须绑定有效租户且不能绑定客户。用户、租户和角色从已验签的令牌恢复，运行请求中的 `userId`、`tenantId` 等伪造字段一律拒绝。若 G0 决定允许系统管理员创建工程师，应修改 `UserController` 的明确策略检查并补充真实登录回归。
15: 
16: ## 准备工程师账号
17: 
18: 以下步骤使用已有用户控制器和激活流程，不直接写数据库：
19: 
20: 1. 租户管理员调用 `POST /api/auth/login` 取得访问令牌。
21: 2. 调用 `POST /api/user?sendActivationMail=false`。不要提交 `id`、`tenantId` 或客户编号；租户由服务端从登录身份取得。
22: 
23:    ```json
24:    {
25:      "email": "simulation-engineer@example.invalid",
26:      "authority": "SIMULATION_ENGINEER"
27:    }
28:    ```
29: 
30: 3. 使用返回的用户 ID 调用 `GET /api/user/{userId}/activationLink`。响应含有一次性激活令牌，只通过受控渠道交给账号使用者，不写入公开记录。
31: 4. 调用 `POST /api/noauth/activate?sendActivationMail=false`，提交激活令牌和符合当前密码策略的新密码。
32: 5. 调用 `POST /api/auth/login`，确认 `/api/auth/user` 返回的 `authority` 为 `SIMULATION_ENGINEER` 后使用令牌运行算例。
33: 
34: 2026-12-15 的隔离实例验收实际完成了租户管理员创建、激活链接、密码激活、密码登录和令牌调用。生成的测试密码只在权限为 `0600` 的临时文件中使用，穷尽验收后已删除；数据库账号为随机生成的测试数据。
35: 
36: ## 页面到 core
37: 
38: `POST /api/simulation/run`，使用 `Content-Type: application/json` 和 `X-Authorization: Bearer <access-token>`。身份信息只取认证上下文。
39: 
40: 请求可以省略默认输入，也可以显式提交唯一支持的算例：
41: 
42: ```json
43: {}
44: ```
45: 
46: ```json
47: {"caseId":"two-bus-20kv-v1"}
48: ```
49: 
50: 请求对象只允许上述字段。数组、标量、空请求体、无效 JSON、错误类型、未知算例、`loadMultiplier`、`tenantId`、`userId` 及其他额外字段均在调用 S1 前拒绝。当前固定算例同步执行一次，不自动重试。
51: 
52: 成功响应只投影公开结果，不转发下游诊断字段：
53: 
54: ```json
55: {
56:   "caseId": "two-bus-20kv-v1",
57:   "converged": true,
58:   "buses": [
59:     {"id": "BUS-SLACK", "voltagePu": 1.0},
60:     {"id": "BUS-LOAD", "voltagePu": 0.9991989968543008}
61:   ],
62:   "lines": [
63:     {"id": "LINE-1", "loadingPercent": 30.16272930776498}
64:   ]
65: }
66: ```
67: 
68: 节点电压单位为标幺值 p.u.，线路负载率单位为百分比 %。接口保留计算数值，显示精度由页面决定。数值验收以同学 1 的 `reference.py` 独立解析结果为基准，绝对容差为电压 `1e-8 p.u.`、负载率 `1e-5` 个百分点。
69: 
70: | HTTP | 域名错误码 | 含义 |
71: |---:|---|---|
72: | 400 | `INVALID_INPUT` | JSON 是对象，但不满足唯一支持算例的字段、类型或取值要求 |
73: | 401 | `AUTHENTICATION` | 未携带、格式错误、签名篡改或过期的令牌 |
74: | 403 | `PERMISSION_DENIED` | 角色无运行权限，或令牌缺少有效租户 |
75: | 415 | 平台通用错误体 | 请求不是 JSON 内容类型 |
76: | 422 | `NOT_CONVERGED` | S1 返回 422，或 S1 成功响应明确报告 `converged=false` |
77: | 502 | `SIMULATION_UNAVAILABLE` | 下游不可达、返回非 200/422 或连接读写失败 |
78: | 502 | `INVALID_SIMULATION_RESULT` | 下游 200 响应不是约定 JSON，标识不符，或数值不是有限数 |
79: | 503 | `SIMULATION_INTERRUPTED` | 等待计算时线程被中断 |
80: | 504 | `SIMULATION_TIMEOUT` | 超过内部请求超时 |
81: 
82: 控制器产生的错误体为精简的 `{"code":"..."}`。认证过滤器、Spring 消息解析及内容类型检查产生的 400/401/403/415 使用工程既有 `SconnectErrorResponse`，包含 `status`、`message`、数值型 `errorCode` 和时间戳。页面应优先按 HTTP 状态处理，并兼容这两种错误体；是否统一封装留给 G0 确认。任何错误体都不包含内部地址、凭证、下游正文或异常栈。
83: 
84: ## core 到仿真服务
85: 
86: 固定算例边界见同学 1 的 `productservices/simulation/README.md`。core 向配置的端点发送 HTTP POST，正文为 `{"caseId":"two-bus-20kv-v1"}`，Content-Type 为 JSON。该正文由 core 的已校验固定算例生成，不是页面原文转发。
87: 
88: | 配置键 | 环境变量 | 默认值 | 说明 |
89: |---|---|---:|---|
90: | `simulation.endpoint` | `SIMULATION_ENDPOINT` | `http://simulation:8080/simulate` | 仅部署配置，不接受页面输入 |
91: | `simulation.connect-timeout-ms` | `SIMULATION_CONNECT_TIMEOUT_MS` | `2000` | TCP 连接超时 |
92: | `simulation.request-timeout-ms` | `SIMULATION_REQUEST_TIMEOUT_MS` | `5000` | 完整内部请求超时 |
93: 
94: 部署时 core 与 S1 位于同一受限内部网络，页面只访问 core。自托管验收不设置此类环境变量时，应显式传入 `--install.data_dir=<已修复的构建数据目录>`，或在常规 ASCII 仓库根目录启动；否则创建租户时可能在加载默认规则链前因无法推断安装资源目录而返回 500。该资源目录问题与仿真权限无关。
95: 
96: ## 当前边界
97: 
98: - 此版本只支持 `two-bus-20kv-v1`；负载倍率、结果对照、历史写入、分页与跨用户查询属于 Sprint 2。
99: - 工程全局请求大小限制为 `/api/**` 16 MiB。S1 对自己收到的规范请求限制为 4096 字节；core 尚未设置更小的端点专属字节上限，后续安全测试应评估并收紧。
100: - 工程师当前的最小权限用于登录、读取自身身份、注销和运行固定算例。页面真实接入与视觉错误展示由同学 3 的集成任务完成。
101: - 实现与验收尚未提交或推送；公开说明不包含测试账号的邮箱、密码或令牌。

(End of file - total 101 lines)
</content>
````

### 实际结果 · `read` · `call_02_ET_ojeYBy4A4EIf9lV7LJDI7804`

````text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/records/sprint-1/B1/20261214-completion/README.md</path>
<type>file</type>
<content>
1: # Sprint 1 后端补齐与真实链路验收
2: 
3: 执行日期：2026-12-15（继续 12 月 14 日的本地工作）。
4: 
5: 基线提交为 `946f90e`（`feat/8-simulation-client`，包含已提交的草稿 PR #10）。本目录中的实现、测试、文档和记录均为本次本地改动，未提交、未推送。关联任务为 [#8](https://github.com/k0mondor/SE-Testing-Lab/issues/8)。
6: 
7: ## 本次结论
8: 
9: 本地候选实现覆盖 Sprint 1 的固定算例、工程师角色、真实登录和服务端拒绝、参数检查、S1 真实调用、异常映射及恢复回归。权限矩阵和错误响应封装仍需 G0 确认，DSH 四角色真实会话仍缺，不能把本次记录写成整个 Issue #8 已验收。
10: 
11: | 验收项 | 结果 | 证据 |
12: |---|---|---|
13: | 工程师角色进入枚举、用户校验、激活、密码登录及 JWT | 通过；四角色 JWT 往返及五类真实账号登录均完成 | `application-tests.txt`、`provision.txt`、`http-live.txt` |
14: | 只有工程师可运行固定算例 | 通过；系统管理员、两个租户管理员、普通客户均被 403 拒绝，未登录/坏令牌/篡改令牌为 401 | `http-live.txt` |
15: | 角色分配和租户边界 | 通过；本租户管理员可创建、激活工程师；普通客户、系统管理员及其他租户管理员均不能分配 | `provision.txt`、`http-live.txt` |
16: | 伪造用户/租户字段及非法参数 | 通过；额外字段、伪造租户、未知算例、错误类型、数组、null、空体、坏 JSON 和非 JSON 类型均拒绝 | `controller-green.txt`、`http-live.txt` |
17: | core 调真实 S1 的数值 | 通过；空对象与显式固定算例均返回两节点、一线路；与同学 1 解析参考的电压/负载率绝对误差在约定容差内 | `http-live.txt`、上一轮 `s1-reference.json` |
18: | 不收敛、坏结果、服务错误、超时与脱敏 | 通过；真实 HTTP 链分别得到 422、502 或 504，响应不含内部地址、凭证或下游正文 | `http-downstream.txt` |
19: | 故障恢复 | 通过；恢复真实 S1 后无需重启 core，工程师再次运行得到 HTTP 200 和完整结果 | `http-recovery.txt` |
20: | 可启动 core 构建与模块回归 | 通过；application 模块四项测试共 12 项通过，boot jar 构建成功 | `application-tests.txt`、`core-application.txt` |
21: | DSH 四角色真实任务及可见会话导出 | 未完成；运行环境没有已配置的老师授权模型或真实会话，未补造记录 | 本说明及上一轮 `dsh-preflight.txt` |
22: 
23: ## 实现范围
24: 
25: - `Authority` 新增 `SIMULATION_ENGINEER`；前端角色枚举和会话 scope 白名单接受该令牌。
26: - 用户校验要求工程师属于请求租户、无客户；控制器只允许本租户管理员分配该角色；JWT 继续按已有工厂签发和验签。
27: - `/api/simulation/run` 从安全上下文检查工程师和有效租户，只接受空对象或唯一固定算例，只向内部 S1 发送规范 JSON，只投影公开结果。
28: - 内部客户端使用连接超时和完整请求超时，区分 422 未收敛、非 200/422、超时、线程中断、坏 JSON 和无效指标；对外只返回固定错误码。
29: - 默认请求超时与 S1 临时契约对齐为 5 秒。连接默认 2 秒。没有新增表或迁移，角色保存在原 `authority` 字段。
30: - 说明见 [Sprint 1 后端接口与账号说明](../../../../docs/backend-sprint1.md)。
31: 
32: ## 模块测试与构建
33: 
34: 环境为 macOS arm64、Temurin JDK 25.0.2、Maven 3.9.14；隔离实例另用 PostgreSQL 16.16、CPython 3.13.2、pandapower 3.5.6 和同学 1 的真实 Waitress 入口。未使用 Docker 作为本次真实登录运行环境。
35: 
36: 1. 新增空请求体测试后，先运行隔离控制器套件。`controller-red.txt` 记录 5 项中 1 项因 `JsonNode.size()` 空指针报错，退出码 1；这是有效功能红灯。修复先校验对象后，`controller-green.txt` 记录 6 项全部通过，含 422、503 脱敏和 504 超时。
37: 2. 按仓库部署脚本生成 `dao:tests` 附属包，并在完整 application 模块中运行：
38: 
39:    ```sh
40:    mvn -B -ntp -f app/deliverable/core/src/application/pom.xml \
41:      -Dtest=SimulationControllerTest,SimulationJwtTest,UserRoleAssignmentTest,SimulationEngineerValidatorTest \
42:      -Dsurefire.failIfNoSpecifiedTests=false test
43:    ```
44: 
45:    `application-tests.txt` 记录 12 项通过、0 失败、0 错误、0 跳过，退出码 0：角色校验 3 项、角色分配拒绝 2 项、JWT 1 项、控制器 6 项。
46: 3. 实际打包使用 `core-application.txt` 的 Maven 命令，生成 `application/target/sconnect-4.4.1-SNAPSHOT-boot.jar`。`core-application.exit` 为 0。首次 `core-package.txt` 失败于跳过测试编译后缺少 `dao:tests`，不是 Java 编译失败；按部署流程补齐后成功。构建默认不跑业务测试，因此构建成功与本目录的 12 项模块测试分开报告。
47: 
48: ## 真实账号与真实 S1
49: 
50: 执行方式见 `provision_live.py`、`verify_sprint1.py`、`downstream_stub.py`、`verify_downstream.py`。脚本只打印步骤和状态，不打印账号、密码、令牌或响应敏感内容。临时凭据文件权限设为 `0600`，验收结束已删除。
51: 
52: 1. 在空 PostgreSQL 用仓库安装器创建 schema 与系统数据。首次安装因仓库已知的 `dashboards.json` 无效 Base64 失败；只对构建暂存目录运行 `deploy/repair-widget-images.mjs` 后，在新空库安装成功。原始应用资料未修改。见 `install-attempt-image-failure.txt`、`install-data-repair.json`、`install-fresh-db-final.txt`。
53: 2. 启动隔离 core。第一次直接启动未传安装资源目录，创建租户时返回 500；显式传入已修复的构建数据目录后，同一代码创建租户、用户和激活链接成功。这一部署注意项已写入接口说明。最终服务启动记录见 `core-start-final.txt`。
54: 3. `provision.txt` 记录随机生成并激活系统管理员、两个租户的管理员、普通客户和仿真工程师；五类账号均真实登录，令牌 profile 中的 authority 正确。
55: 4. `http-live.txt` 共 56 条通过：普通/系统/租户管理员运行拒绝，跨租户角色分配拒绝，坏密码和令牌拒绝，非法输入拒绝，工程师两次真实运行及数值参考通过。
56: 5. 停掉真实 S1 后，在同一端口启动本目录故障桩。`http-downstream.txt` 共 6 条通过：S1 422 和结果 `converged=false` 均映射 422；坏结果映射 502；含内部地址/伪凭证的 503 映射为不含敏感信息的 502；慢响应 5.01 秒得到 504。恢复真实 S1 后，`http-recovery.txt` 记录无需重启 core 即再次成功。
57: 
58: 真实运行只监听回环端口。验收后 core、S1、桩进程和隔离 PostgreSQL 已正常停止，数据目录保留；没有清空既有数据库或容器卷。
59: 
60: ## 保留的失败与缺失
61: 
62: - `controller-red.txt` 是有效 TDD 红灯，随后同一套件在 `controller-green.txt` 转绿。
63: - `core-package.txt`、`core-install.txt`、`core-install-all.txt` 和初次 `application-tests.txt` 保留构建/缓存问题：分别是缺少 `dao:tests`、沙箱禁止写 Maven 缓存、离线缺打包插件依赖、离线缺 Surefire JUnit 运行器。它们均未计作功能失败，依赖补齐后的最终结果单独保存。
64: - `install-attempt-image-failure.txt` 是环境/初始化数据问题；使用部署脚本已有修复后的结果单独保存，未修改原始资料。
65: - DSH 0.2.2-rc.5 与四个角色预设仍可加载，但本次机器没有老师授权的可用模型配置，也没有可恢复的真实主/子会话。本目录没有伪造 DSH 会话、角色交接或工具调用导出；任务 #8 的该项仍由真实会话补齐。
66: - 页面接入、独立系统测试、部署人员复现和组长 G0 审核不在同学 2 模块结论内。
67: 
68: ## 文件校验
69: 
70: `SHA256SUMS.txt` 列出本目录证据文件的 SHA-256。退出码记录中，服务进程为人工停止故为 130；测试和脚本退出码以各自 `.exit` 文件为准。

(End of file - total 70 lines)
</content>
````

## 工具调用 · `read`

调用 ID：`call_00_nYTz3Ylq9GtUtNjIhrgq6785`

```text
{
  "file_path": "docs/requirements.md"
}
```

## 工具调用 · `read`

调用 ID：`call_01_IGhabmtANq1VQjD5SS7F6054`

```text
{
  "file_path": "docs/team-plan/README.md"
}
```

### 实际结果 · `read` · `call_00_nYTz3Ylq9GtUtNjIhrgq6785`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/docs/requirements.md</path>
<type>file</type>
<content>
1: # 需求与验收
2: 
3: 待确认仿真范围、角色权限、算例、参数单位、结果字段和异常情况。每条需求记录ID、验收条件、负责人及测试ID。以meterials/docs中的老师原文为依据。

(End of file - total 3 lines)
</content>
```

### 实际结果 · `read` · `call_01_IGhabmtANq1VQjD5SS7F6054`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/docs/team-plan/README.md</path>
<type>file</type>
<content>
1: # 项目计划与成员任务书
2: 
3: 编制日期：2026年12月9日。内部交付日期：2026年12月24日。课程截止日期：2026年12月29日。
4: 
5: 本目录包含总体实施计划及五份成员任务书。总体计划规定项目范围、阶段目标、交付要求与协作规则；成员任务书规定个人职责、阶段任务、提交成果、验收标准和PR依赖关系。组员姓名确定后，替换“同学1～5”编号。
6: 
7: |负责人|职责|文档|
8: |---|---|---|
9: |组长|需求范围与接口审批、全部PR审核、Sprint验收、阶段报告及最终发布|[总体实施计划](01-overall-plan.md)|
10: |同学1|仿真服务、算例及数值验证|[仿真服务任务书](02-simulation.md)|
11: |同学2|角色权限、核心接口及历史记录|[核心后端任务书](03-backend.md)|
12: |同学3|仿真页面、使用说明、PPT及演示|[前端与演示任务书](04-frontend-demo.md)|
13: |同学4|原版测试、新功能测试及最终回归测试|[功能测试任务书](05-functional-testing.md)|
14: |同学5|部署、持续集成、非功能测试及运行记录归档|[部署与归档任务书](06-deployment-evidence.md)|
15: 
16: ## 执行顺序
17: 
18: 1. 全体成员阅读总体计划及对应任务书，确认职责与阶段提交日期。
19: 2. 组长在12月10日前确认第一阶段需求、接口及验收条件。
20: 3. 各成员根据任务创建Issue，在独立分支实施并提交PR。全部PR由组长审核。
21: 4. 每个Sprint结束前提交模块成果、测试结果和运行记录，由组长组织验收。
22: 
23: 环境配置参见[部署指南](../../deploy/README.md)，四角色Agent配置参见[Agent使用指南](../../agent-team/README.md)。正式运行记录与阶段报告保存在records目录，教师原始资料保存在meterials目录。

(End of file - total 23 lines)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_02_aUIdMZTci1Ji31v9cjMz7949`

```text
{
  "description": "查看后端相关差异",
  "command": "env GIT_CONFIG_COUNT=0 git diff -- app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java"
}
```

### 实际结果 · `bash` · `call_02_aUIdMZTci1Ji31v9cjMz7949`

```text
diff --git a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java
index 8357d95..50dfeab 100644
--- a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java
+++ b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java
@@ -73,7 +73,7 @@ public class AuthController extends BaseController {
 
     @ApiOperation(value = "Get current User (getUser)",
             notes = "Get the information about the User which credentials are used to perform this REST API call.")
-    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
+    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER', 'SIMULATION_ENGINEER')")
     @GetMapping(value = "/auth/user")
     public User getUser() throws SconnectException {
         SecurityUser securityUser = getCurrentUser();
@@ -84,7 +84,7 @@ public class AuthController extends BaseController {
 
     @ApiOperation(value = "Logout (logout)",
             notes = "Special API call to record the 'logout' of the user to the Audit Logs. Since platform uses [JWT](https://jwt.io/), the actual logout is the procedure of clearing the [JWT](https://jwt.io/) token on the client side. ")
-    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
+    @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER', 'SIMULATION_ENGINEER')")
     @PostMapping(value = "/auth/logout")
     public void logout(HttpServletRequest request) throws SconnectException {
         logLogoutAction(request);
diff --git a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java
index 03c6d14..af346df 100644
--- a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java
+++ b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java
@@ -219,6 +219,12 @@ public class UserController extends BaseController {
             @Parameter(description = "A list of entity group ids, separated by comma ','", array = @ArraySchema(schema = @Schema(type = "string")))
             @RequestParam(name = "entityGroupIds", required = false) String[] strEntityGroupIds,
             HttpServletRequest request) throws SconnectException {
+        if (user.getAuthority() == Authority.SIMULATION_ENGINEER &&
+                (getCurrentUser().getAuthority() != Authority.TENANT_ADMIN ||
+                 (user.getTenantId() != null && !user.getTenantId().equals(getCurrentUser().getTenantId())))) {
+            throw new SconnectException("Only the owning tenant administrator can manage simulation engineers",
+                    SconnectErrorCode.PERMISSION_DENIED);
+        }
         if (!Authority.SYS_ADMIN.equals(getCurrentUser().getAuthority())) {
             user.setTenantId(getCurrentUser().getTenantId());
         }
diff --git a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java
index f85da6d..6cfdf72 100644
--- a/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java
+++ b/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java
@@ -10,6 +10,12 @@ import java.time.Duration;
 
 /** The endpoint comes from service configuration. Callers supply validated JSON. */
 public final class SimulationClient {
+    public static final class NotConvergedException extends IOException {
+        public NotConvergedException() {
+            super("Simulation did not converge");
+        }
+    }
+
     private final HttpClient client;
     private final URI endpoint;
     private final Duration requestTimeout;
@@ -35,6 +41,9 @@ public final class SimulationClient {
         } catch (IOException e) {
             throw new IOException("Simulation service unavailable");
         }
+        if (response.statusCode() == 422) {
+            throw new NotConvergedException();
+        }
         if (response.statusCode() != 200) {
             throw new IOException("Simulation service returned an unsuccessful response");
         }
diff --git a/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java b/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java
index 5e743a5..bdb7ac7 100644
--- a/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java
+++ b/app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java
@@ -7,6 +7,7 @@ public enum Authority {
     SYS_ADMIN(0),
     TENANT_ADMIN(1),
     CUSTOMER_USER(2),
+    SIMULATION_ENGINEER(3),
 
     REFRESH_TOKEN(10),
     PRE_VERIFICATION_TOKEN(11),
diff --git a/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java b/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java
index 03b8b66..827358f 100644
--- a/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java
+++ b/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java
@@ -93,6 +93,11 @@ public class UserDataValidator extends DataValidator<User> {
                     throw new DataValidationException("System administrator can't be assigned neither to tenant nor to customer!");
                 }
                 break;
+            case SIMULATION_ENGINEER:
+                if (tenantId.isNullUid() || !customerId.isNullUid() || !tenantId.equals(requestTenantId)) {
+                    throw new DataValidationException("Simulation engineer requires the current tenant and no customer!");
+                }
+                break;
             case TENANT_ADMIN:
                 if (tenantId.getId().equals(ModelConstants.NULL_UUID)) {
                     throw new DataValidationException("Tenant administrator should be assigned to tenant!");
diff --git a/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java b/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java
index 4b52d10..06b57c2 100644
--- a/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java
+++ b/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java
@@ -222,7 +222,8 @@ public class UserServiceImpl extends AbstractCachedEntityService<UserCacheKey, U
         log.trace("Executing saveUser [{}]", user);
         User oldUser = null;
         if (doValidate) {
-            oldUser = userValidator.validate(user, User::getTenantId);
+            oldUser = userValidator.validate(user, candidate -> candidate.getAuthority() == Authority.SIMULATION_ENGINEER
+                    ? tenantId : candidate.getTenantId());
         } else if (user.getId() != null) {
             oldUser = findUserById(tenantId, user.getId());
         }
```

## 工具调用 · `read`

调用 ID：`call_00_d3BIYdrGt2XhtFSdX2CV5583`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java"
}
```

### 实际结果 · `read` · `call_00_d3BIYdrGt2XhtFSdX2CV5583`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.fasterxml.jackson.core.JsonProcessingException;
4: import com.fasterxml.jackson.databind.JsonNode;
5: import com.fasterxml.jackson.databind.ObjectMapper;
6: import com.sconnect.server.service.simulation.SimulationClient;
7: import org.springframework.beans.factory.annotation.Value;
8: import org.springframework.http.ResponseEntity;
9: import org.springframework.security.access.prepost.PreAuthorize;
10: import org.springframework.web.bind.annotation.PostMapping;
11: import org.springframework.web.bind.annotation.RequestBody;
12: import org.springframework.web.bind.annotation.RequestMapping;
13: import org.springframework.web.bind.annotation.RestController;
14: 
15: import java.io.IOException;
16: import java.net.URI;
17: import java.net.http.HttpTimeoutException;
18: import java.time.Duration;
19: import java.util.ArrayList;
20: import java.util.List;
21: import java.util.Map;
22: 
23: @RestController
24: @RequestMapping("/api/simulation")
25: public class SimulationController {
26:     private static final String CASE_ID = "two-bus-20kv-v1";
27:     private final SimulationClient client;
28:     private final ObjectMapper mapper;
29: 
30:     public SimulationController(ObjectMapper mapper,
31:             @Value("${simulation.endpoint:http://simulation:8080/simulate}") URI endpoint,
32:             @Value("${simulation.connect-timeout-ms:2000}") int connectMs,
33:             @Value("${simulation.request-timeout-ms:5000}") int requestMs) {
34:         this.mapper = mapper;
35:         this.client = new SimulationClient(endpoint, Duration.ofMillis(connectMs), Duration.ofMillis(requestMs));
36:     }
37: 
38:     @PostMapping("/run")
39:     @PreAuthorize("hasAuthority('SIMULATION_ENGINEER') and principal.id != null and principal.tenantId != null and !principal.tenantId.isNullUid()")
40:     public ResponseEntity<?> run(@RequestBody JsonNode input) {
41:         if (input == null || !input.isObject()) {
42:             return error(400, "INVALID_INPUT");
43:         }
44:         boolean fixedCase = input.size() == 1 && CASE_ID.equals(input.path("caseId").textValue());
45:         if (!input.isEmpty() && !fixedCase) {
46:             return error(400, "INVALID_INPUT");
47:         }
48:         try {
49:             JsonNode result = mapper.readTree(client.run(mapper.writeValueAsString(Map.of("caseId", CASE_ID))));
50:             if (result == null || !result.path("converged").isBoolean()
51:                     || !CASE_ID.equals(result.path("caseId").textValue())) {
52:                 return error(502, "INVALID_SIMULATION_RESULT");
53:             }
54:             if (!result.get("converged").booleanValue()) {
55:                 return error(422, "NOT_CONVERGED");
56:             }
57:             var buses = rows(result.path("buses"), "voltagePu");
58:             var lines = rows(result.path("lines"), "loadingPercent");
59:             if (buses == null || lines == null) {
60:                 return error(502, "INVALID_SIMULATION_RESULT");
61:             }
62:             return ResponseEntity.ok(Map.of("caseId", CASE_ID, "converged", true, "buses", buses, "lines", lines));
63:         } catch (SimulationClient.NotConvergedException e) {
64:             return error(422, "NOT_CONVERGED");
65:         } catch (HttpTimeoutException e) {
66:             return error(504, "SIMULATION_TIMEOUT");
67:         } catch (JsonProcessingException e) {
68:             return error(502, "INVALID_SIMULATION_RESULT");
69:         } catch (IOException e) {
70:             return error(502, "SIMULATION_UNAVAILABLE");
71:         } catch (InterruptedException e) {
72:             Thread.currentThread().interrupt();
73:             return error(503, "SIMULATION_INTERRUPTED");
74:         }
75:     }
76: 
77:     private List<Map<String, Object>> rows(JsonNode records, String metric) {
78:         if (!records.isArray() || records.isEmpty()) return null;
79:         var rows = new ArrayList<Map<String, Object>>();
80:         for (JsonNode record : records) {
81:             var id = record.path("id");
82:             var value = record.path(metric);
83:             if (!id.isTextual() || id.textValue().isBlank() || !value.isNumber() || !Double.isFinite(value.doubleValue())) {
84:                 return null;
85:             }
86:             rows.add(Map.of("id", id.textValue(), metric, value.doubleValue()));
87:         }
88:         return rows;
89:     }
90: 
91:     private ResponseEntity<?> error(int status, String code) {
92:         return ResponseEntity.status(status).body(Map.of("code", code));
93:     }
94: }

(End of file - total 94 lines)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_01_uEw7CpzS74KERzkcfLEb6844`

```text
{
  "description": "查看新增测试文件列表",
  "command": "find app/deliverable/core/src/application/src/test/java/com/sconnect/server -type f -newer docs/team-plan/README.md | sort"
}
```

### 实际结果 · `bash` · `call_01_uEw7CpzS74KERzkcfLEb6844`

```text
app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java
app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java
app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/UserRoleAssignmentTest.java
app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/service/validator/SimulationEngineerValidatorTest.java
```

## 工具调用 · `read`

调用 ID：`call_00_YBHb8xMuzbLurfZSJX5l4156`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/UserRoleAssignmentTest.java"
}
```

## 工具调用 · `read`

调用 ID：`call_01_RAIyOMzX3uuVx5R2gQ0U5739`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java"
}
```

## 工具调用 · `read`

调用 ID：`call_02_yeJrph6EUysDXh6mD6rl4392`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/service/validator/SimulationEngineerValidatorTest.java"
}
```

### 实际结果 · `read` · `call_00_YBHb8xMuzbLurfZSJX5l4156`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/UserRoleAssignmentTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.sconnect.rule.engine.api.MailService;
4: import com.sconnect.server.common.data.User;
5: import com.sconnect.server.common.data.exception.SconnectErrorCode;
6: import com.sconnect.server.common.data.exception.SconnectException;
7: import com.sconnect.server.common.data.id.TenantId;
8: import com.sconnect.server.common.data.id.UserId;
9: import com.sconnect.server.common.data.security.Authority;
10: import com.sconnect.server.dao.entity.EntityService;
11: import com.sconnect.server.service.entitiy.user.ScUserService;
12: import com.sconnect.server.service.query.EntityQueryService;
13: import com.sconnect.server.service.security.model.SecurityUser;
14: import com.sconnect.server.service.security.model.token.JwtTokenFactory;
15: import com.sconnect.server.service.security.permission.UserPermissionsService;
16: import org.junit.jupiter.api.AfterEach;
17: import org.junit.jupiter.api.Test;
18: import org.springframework.context.ApplicationEventPublisher;
19: import org.springframework.security.authentication.TestingAuthenticationToken;
20: import org.springframework.security.core.context.SecurityContextHolder;
21: 
22: import java.util.UUID;
23: 
24: import static org.junit.jupiter.api.Assertions.assertEquals;
25: import static org.junit.jupiter.api.Assertions.assertThrows;
26: import static org.mockito.Mockito.mock;
27: 
28: class UserRoleAssignmentTest {
29:     private static final TenantId TENANT = TenantId.fromUUID(UUID.randomUUID());
30: 
31:     private final UserController controller = new UserController(
32:             mock(MailService.class),
33:             mock(UserPermissionsService.class),
34:             mock(JwtTokenFactory.class),
35:             mock(ApplicationEventPublisher.class),
36:             mock(ScUserService.class),
37:             mock(EntityQueryService.class),
38:             mock(EntityService.class));
39: 
40:     @AfterEach
41:     void clearSecurityContext() {
42:         SecurityContextHolder.clearContext();
43:     }
44: 
45:     @Test
46:     void ordinaryUsersAndSystemAdministratorsCannotAssignEngineerRole() {
47:         for (Authority caller : new Authority[]{Authority.CUSTOMER_USER, Authority.SYS_ADMIN}) {
48:             authenticate(caller, TENANT);
49:             assertDenied(engineer(TENANT));
50:         }
51:     }
52: 
53:     @Test
54:     void tenantAdministratorCannotAssignEngineerToAnotherTenant() {
55:         authenticate(Authority.TENANT_ADMIN, TENANT);
56:         assertDenied(engineer(TenantId.fromUUID(UUID.randomUUID())));
57:     }
58: 
59:     private void authenticate(Authority authority, TenantId tenantId) {
60:         var principal = new SecurityUser(new UserId(UUID.randomUUID()));
61:         principal.setAuthority(authority);
62:         principal.setTenantId(tenantId);
63:         SecurityContextHolder.getContext().setAuthentication(
64:                 new TestingAuthenticationToken(principal, null, authority.name()));
65:     }
66: 
67:     private void assertDenied(User user) {
68:         var error = assertThrows(SconnectException.class,
69:                 () -> controller.saveUser(user, false, null, null, null));
70:         assertEquals(SconnectErrorCode.PERMISSION_DENIED, error.getErrorCode());
71:     }
72: 
73:     private static User engineer(TenantId tenantId) {
74:         var user = new User();
75:         user.setEmail("engineer@example.invalid");
76:         user.setAuthority(Authority.SIMULATION_ENGINEER);
77:         user.setTenantId(tenantId);
78:         return user;
79:     }
80: }

(End of file - total 80 lines)
</content>
```

### 实际结果 · `read` · `call_01_RAIyOMzX3uuVx5R2gQ0U5739`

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

### 实际结果 · `read` · `call_02_yeJrph6EUysDXh6mD6rl4392`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/service/validator/SimulationEngineerValidatorTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.dao.service.validator;
2: 
3: import com.sconnect.server.common.data.User;
4: import com.sconnect.server.common.data.id.CustomerId;
5: import com.sconnect.server.common.data.id.EntityId;
6: import com.sconnect.server.common.data.id.TenantId;
7: import com.sconnect.server.common.data.security.Authority;
8: import com.sconnect.server.dao.customer.CustomerDao;
9: import com.sconnect.server.dao.tenant.TenantService;
10: import com.sconnect.server.exception.DataValidationException;
11: import org.junit.jupiter.api.BeforeEach;
12: import org.junit.jupiter.api.Test;
13: import org.springframework.test.util.ReflectionTestUtils;
14: 
15: import java.util.UUID;
16: 
17: import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
18: import static org.junit.jupiter.api.Assertions.assertThrows;
19: import static org.mockito.Mockito.mock;
20: import static org.mockito.Mockito.verifyNoInteractions;
21: import static org.mockito.Mockito.when;
22: 
23: class SimulationEngineerValidatorTest {
24:     private static final TenantId TENANT = TenantId.fromUUID(UUID.randomUUID());
25:     private static final TenantId OTHER_TENANT = TenantId.fromUUID(UUID.randomUUID());
26: 
27:     private final TenantService tenants = mock(TenantService.class);
28:     private final CustomerDao customers = mock(CustomerDao.class);
29:     private final TestValidator validator = new TestValidator();
30: 
31:     private static class TestValidator extends UserDataValidator {
32:         void check(TenantId requestTenant, User user) {
33:             validateDataImpl(requestTenant, user);
34:         }
35:     }
36: 
37:     @BeforeEach
38:     void setUp() {
39:         ReflectionTestUtils.setField(validator, "tenantService", tenants);
40:         ReflectionTestUtils.setField(validator, "customerDao", customers);
41:         when(tenants.tenantExists(TENANT)).thenReturn(true);
42:     }
43: 
44:     @Test
45:     void engineerMustBelongOnlyToTheCurrentTenant() {
46:         assertDoesNotThrow(() -> validator.check(TENANT, engineer(TENANT)));
47: 
48:         assertThrows(DataValidationException.class, () -> validator.check(TENANT, engineer(OTHER_TENANT)));
49:         assertThrows(DataValidationException.class, () -> validator.check(TENANT, engineer(TenantId.SYS_TENANT_ID)));
50: 
51:         var withoutTenant = engineer(null);
52:         assertThrows(DataValidationException.class, () -> validator.check(TENANT, withoutTenant));
53:         verifyNoInteractions(customers);
54:     }
55: 
56:     @Test
57:     void engineerCannotBeAssignedToACustomer() {
58:         var user = engineer(TENANT);
59:         user.setCustomerId(new CustomerId(UUID.randomUUID()));
60:         assertThrows(DataValidationException.class, () -> validator.check(TENANT, user));
61:         verifyNoInteractions(customers);
62:     }
63: 
64:     @Test
65:     void existingRoleValidationRemainsAvailable() {
66:         var tenantAdmin = user(Authority.TENANT_ADMIN, TENANT);
67:         tenantAdmin.setCustomerId(new CustomerId(EntityId.NULL_UUID));
68:         assertDoesNotThrow(() -> validator.check(TENANT, tenantAdmin));
69: 
70:         var sysAdmin = user(Authority.SYS_ADMIN, TenantId.SYS_TENANT_ID);
71:         sysAdmin.setCustomerId(new CustomerId(EntityId.NULL_UUID));
72:         assertDoesNotThrow(() -> validator.check(TENANT, sysAdmin));
73:     }
74: 
75:     private static User engineer(TenantId tenantId) {
76:         return user(Authority.SIMULATION_ENGINEER, tenantId);
77:     }
78: 
79:     private static User user(Authority authority, TenantId tenantId) {
80:         var user = new User();
81:         user.setEmail("role-check@example.invalid");
82:         user.setAuthority(authority);
83:         user.setTenantId(tenantId);
84:         return user;
85:     }
86: }

(End of file - total 86 lines)
</content>
```

## 工具调用 · `read`

调用 ID：`call_00_89TOi7PgORo4RjQfO7SY5680`

```text
{
  "file_path": "app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java"
}
```

### 实际结果 · `read` · `call_00_89TOi7PgORo4RjQfO7SY5680`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.controller;
2: 
3: import com.fasterxml.jackson.databind.ObjectMapper;
4: import com.sun.net.httpserver.HttpServer;
5: import org.junit.jupiter.api.AfterEach;
6: import org.junit.jupiter.api.BeforeEach;
7: import org.junit.jupiter.api.Test;
8: import org.springframework.aop.framework.ProxyFactory;
9: import org.springframework.security.access.AccessDeniedException;
10: import org.springframework.security.authentication.TestingAuthenticationToken;
11: import org.springframework.security.authorization.method.AuthorizationManagerBeforeMethodInterceptor;
12: import org.springframework.security.core.context.SecurityContextHolder;
13: 
14: import java.net.InetSocketAddress;
15: import java.net.URI;
16: import java.nio.charset.StandardCharsets;
17: import java.util.UUID;
18: 
19: import static org.junit.jupiter.api.Assertions.*;
20: 
21: class SimulationControllerTest {
22:     private final ObjectMapper mapper = new ObjectMapper();
23:     public record TestTenant(boolean nullUid) {
24:         public boolean isNullUid() { return nullUid; }
25:     }
26: 
27:     public record TestPrincipal(UUID id, TestTenant tenantId) {}
28: 
29:     private final TestPrincipal principal = new TestPrincipal(UUID.randomUUID(), new TestTenant(false));
30:     private HttpServer downstream;
31:     private SimulationController controller;
32:     private volatile String response;
33:     private volatile int calls;
34:     private volatile int status = 200;
35:     private volatile String sentCase;
36:     private volatile long delayMs;
37: 
38:     @BeforeEach
39:     void setup() throws Exception {
40:         downstream = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
41:         downstream.createContext("/run", exchange -> {
42:             try (exchange) {
43:                 calls++;
44:                 if (delayMs > 0) {
45:                     try {
46:                         Thread.sleep(delayMs);
47:                     } catch (InterruptedException e) {
48:                         Thread.currentThread().interrupt();
49:                         return;
50:                     }
51:                 }
52:                 sentCase = mapper.readTree(exchange.getRequestBody()).path("caseId").asText();
53:                 byte[] bytes = response.getBytes(StandardCharsets.UTF_8);
54:                 exchange.sendResponseHeaders(status, bytes.length);
55:                 exchange.getResponseBody().write(bytes);
56:             }
57:         });
58:         downstream.start();
59:         var uri = URI.create("http://127.0.0.1:" + downstream.getAddress().getPort() + "/run");
60:         controller = new SimulationController(mapper, uri, 1000, 2000);
61:     }
62: 
63:     @AfterEach
64:     void stop() {
65:         SecurityContextHolder.clearContext();
66:         downstream.stop(0);
67:     }
68: 
69:     @Test
70:     void methodSecurityDeniesOtherRolesBeforeDispatch() throws Exception {
71:         var factory = new ProxyFactory(controller);
72:         factory.setProxyTargetClass(true);
73:         factory.addAdvisor(AuthorizationManagerBeforeMethodInterceptor.preAuthorize());
74:         var secured = (SimulationController) factory.getProxy();
75:         for (String role : new String[]{"CUSTOMER_USER", "SYS_ADMIN", "TENANT_ADMIN"}) {
76:             SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(principal, null, role));
77:             assertThrows(AccessDeniedException.class, () -> secured.run(mapper.createObjectNode()));
78:         }
79:         var invalidTenant = new TestPrincipal(UUID.randomUUID(), new TestTenant(true));
80:         SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(invalidTenant, null, "SIMULATION_ENGINEER"));
81:         assertThrows(AccessDeniedException.class, () -> secured.run(mapper.createObjectNode()));
82:         assertEquals(0, calls);
83:         SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(principal, null, "SIMULATION_ENGINEER"));
84:         status = 422;
85:         response = "{}";
86:         assertEquals(422, secured.run(mapper.createObjectNode()).getStatusCode().value());
87:     }
88: 
89:     @Test
90:     void fixedCaseReturnsOnlyPublicFields() throws Exception {
91:         response = """
92:                 {"caseId":"two-bus-20kv-v1","converged":true,"buses":[{"id":"b1","voltagePu":1.02}],"lines":[{"id":"l1","loadingPercent":42.3}],"diagnostics":"internal"}
93:                 """;
94:         var actual = controller.run(mapper.createObjectNode());
95:         assertEquals("two-bus-20kv-v1", sentCase);
96:         assertEquals(200, actual.getStatusCode().value());
97:         var body = mapper.valueToTree(actual.getBody());
98:         assertEquals(1.02, body.at("/buses/0/voltagePu").asDouble());
99:         assertFalse(body.has("diagnostics"));
100:     }
101: 
102:     @Test
103:     void unexpectedFieldsAreRejectedBeforeCallingService() throws Exception {
104:         for (String key : new String[]{"tenantId", "userId", "loadMultiplier"}) {
105:             assertEquals(400, controller.run(mapper.createObjectNode().put(key, "invalid")).getStatusCode().value());
106:         }
107:         assertEquals(0, calls);
108:     }
109: 
110:     @Test
111:     void nullBodyIsRejectedBeforeCallingService() throws Exception {
112:         var actual = controller.run(null);
113:         assertEquals(400, actual.getStatusCode().value());
114:         assertEquals("INVALID_INPUT", mapper.valueToTree(actual.getBody()).path("code").asText());
115:         assertEquals(0, calls);
116:     }
117: 
118:     @Test
119:     void distinguishesNonConvergenceFromBrokenServiceResponse() throws Exception {
120:         status = 422;
121:         response = "{}";
122:         assertEquals(422, controller.run(mapper.createObjectNode()).getStatusCode().value());
123:         status = 200;
124:         for (String invalid : new String[]{"{}", "malformed", "{\"converged\":true}"}) {
125:             response = invalid;
126:             assertEquals(502, controller.run(mapper.createObjectNode()).getStatusCode().value());
127:         }
128:     }
129: 
130:     @Test
131:     void mapsServiceFailureAndTimeoutWithoutReturningDownstreamDetails() throws Exception {
132:         status = 503;
133:         response = "{\"error\":{\"message\":\"http://internal.invalid secret-token stack-trace\"}}";
134:         var unavailable = controller.run(mapper.createObjectNode());
135:         assertEquals(502, unavailable.getStatusCode().value());
136:         assertEquals("{\"code\":\"SIMULATION_UNAVAILABLE\"}", mapper.writeValueAsString(unavailable.getBody()));
137: 
138:         var uri = URI.create("http://127.0.0.1:" + downstream.getAddress().getPort() + "/run");
139:         var shortRequestController = new SimulationController(mapper, uri, 1000, 100);
140:         delayMs = 500;
141:         var timedOut = shortRequestController.run(mapper.createObjectNode());
142:         assertEquals(504, timedOut.getStatusCode().value());
143:         assertEquals("{\"code\":\"SIMULATION_TIMEOUT\"}", mapper.writeValueAsString(timedOut.getBody()));
144:     }
145: }

(End of file - total 145 lines)
</content>
```

## 工具调用 · `read`

调用 ID：`call_00_CZPAZj92BqagnLhbQTqo5806`

```text
{
  "file_path": "app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java",
  "offset": 55,
  "limit": 90
}
```

## 工具调用 · `read`

调用 ID：`call_01_Hqy3F6CF5rDA3q813XZx9681`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java",
  "offset": 200,
  "limit": 70
}
```

## 工具调用 · `read`

调用 ID：`call_02_lTuVpBlqD8Fp2NUPRYDk3418`

```text
{
  "file_path": "app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java",
  "offset": 195,
  "limit": 55
}
```

### 实际结果 · `read` · `call_00_CZPAZj92BqagnLhbQTqo5806`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java</path>
<type>file</type>
<content>
55:             throw new DataValidationException("Can't update user tenant id!");
56:         }
57:         if (!old.getAuthority().equals(user.getAuthority())) {
58:             throw new DataValidationException("Can't update user authority!");
59:         }
60:         if (!old.getCustomerId().equals(user.getCustomerId())) {
61:             throw new DataValidationException("Can't update user customer id!");
62:         }
63:         return old;
64:     }
65: 
66:     @Override
67:     protected void validateDataImpl(TenantId requestTenantId, User user) {
68:         if (StringUtils.isEmpty(user.getEmail())) {
69:             throw new DataValidationException("User email should be specified!");
70:         }
71: 
72:         validateEmail(user.getEmail());
73: 
74:         Authority authority = user.getAuthority();
75:         if (authority == null) {
76:             throw new DataValidationException("User authority isn't defined!");
77:         }
78:         TenantId tenantId = user.getTenantId();
79:         if (tenantId == null) {
80:             tenantId = TenantId.fromUUID(ModelConstants.NULL_UUID);
81:             user.setTenantId(tenantId);
82:         }
83:         CustomerId customerId = user.getCustomerId();
84:         if (customerId == null) {
85:             customerId = new CustomerId(ModelConstants.NULL_UUID);
86:             user.setCustomerId(customerId);
87:         }
88: 
89:         switch (authority) {
90:             case SYS_ADMIN:
91:                 if (!tenantId.getId().equals(ModelConstants.NULL_UUID)
92:                         || !customerId.getId().equals(ModelConstants.NULL_UUID)) {
93:                     throw new DataValidationException("System administrator can't be assigned neither to tenant nor to customer!");
94:                 }
95:                 break;
96:             case SIMULATION_ENGINEER:
97:                 if (tenantId.isNullUid() || !customerId.isNullUid() || !tenantId.equals(requestTenantId)) {
98:                     throw new DataValidationException("Simulation engineer requires the current tenant and no customer!");
99:                 }
100:                 break;
101:             case TENANT_ADMIN:
102:                 if (tenantId.getId().equals(ModelConstants.NULL_UUID)) {
103:                     throw new DataValidationException("Tenant administrator should be assigned to tenant!");
104:                 } else if (!customerId.getId().equals(ModelConstants.NULL_UUID)) {
105:                     throw new DataValidationException("Tenant administrator can't be assigned to customer!");
106:                 }
107:                 break;
108:             case CUSTOMER_USER:
109:                 if (tenantId.getId().equals(ModelConstants.NULL_UUID)
110:                         || customerId.getId().equals(ModelConstants.NULL_UUID)) {
111:                     throw new DataValidationException("Customer user should be assigned to customer!");
112:                 }
113:                 break;
114:             default:
115:                 break;
116:         }
117: 
118:         if (!tenantId.getId().equals(ModelConstants.NULL_UUID)) {
119:             if (!tenantService.tenantExists(user.getTenantId())) {
120:                 throw new DataValidationException("User is referencing to non-existent tenant!");
121:             }
122:         }
123:         if (!customerId.getId().equals(ModelConstants.NULL_UUID)) {
124:             Customer customer = customerDao.findById(tenantId, user.getCustomerId().getId());
125:             if (customer == null) {
126:                 throw new DataValidationException("User is referencing to non-existent customer!");
127:             } else if (!customer.getTenantId().getId().equals(tenantId.getId())) {
128:                 throw new DataValidationException("User can't be assigned to customer from different tenant!");
129:             }
130:         }
131:     }
132: }

(End of file - total 132 lines)
</content>
```

### 实际结果 · `read` · `call_01_Hqy3F6CF5rDA3q813XZx9681`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java</path>
<type>file</type>
<content>
200:         return tokenFactory.createTokenPair(securityUser);
201:     }
202: 
203:     @ApiOperation(value = "Save Or update User (saveUser)",
204:             notes = "Create or update the User. When creating user, platform generates User Id as " + UUID_WIKI_LINK +
205:                     "The newly created User Id will be present in the response. " +
206:                     "Specify existing User Id to update the device. " +
207:                     "Referencing non-existing User Id will cause 'Not Found' error." +
208:                     "\n\nDevice email is unique for entire platform setup.\n\n" +
209:                     "Remove 'id', 'tenantId' and optionally 'customerId' from the request body example (below) to create new User entity." +
210:                     RBAC_WRITE_CHECK)
211:     @PreAuthorize("hasAnyAuthority('SYS_ADMIN', 'TENANT_ADMIN', 'CUSTOMER_USER')")
212:     @PostMapping(value = "/user")
213:     public User saveUser(
214:             @Parameter(description = "A JSON value representing the User.", required = true)
215:             @RequestBody User user,
216:             @Parameter(description = "Send activation email (or use activation link)", schema = @Schema(defaultValue = "true"))
217:             @RequestParam(required = false, defaultValue = "true") boolean sendActivationMail,
218:             @RequestParam(name = "entityGroupId", required = false) String strEntityGroupId,
219:             @Parameter(description = "A list of entity group ids, separated by comma ','", array = @ArraySchema(schema = @Schema(type = "string")))
220:             @RequestParam(name = "entityGroupIds", required = false) String[] strEntityGroupIds,
221:             HttpServletRequest request) throws SconnectException {
222:         if (user.getAuthority() == Authority.SIMULATION_ENGINEER &&
223:                 (getCurrentUser().getAuthority() != Authority.TENANT_ADMIN ||
224:                  (user.getTenantId() != null && !user.getTenantId().equals(getCurrentUser().getTenantId())))) {
225:             throw new SconnectException("Only the owning tenant administrator can manage simulation engineers",
226:                     SconnectErrorCode.PERMISSION_DENIED);
227:         }
228:         if (!Authority.SYS_ADMIN.equals(getCurrentUser().getAuthority())) {
229:             user.setTenantId(getCurrentUser().getTenantId());
230:         }
231: 
232:         List<EntityGroupId> entityGroupIds = new ArrayList<>();
233:         List<EntityGroup> entityGroups = new ArrayList<>();
234:         String[] groupIds = null;
235:         if (!StringUtils.isEmpty(strEntityGroupId)) {
236:             groupIds = new String[]{strEntityGroupId};
237:         } else if (strEntityGroupIds != null && strEntityGroupIds.length > 0) {
238:             groupIds = strEntityGroupIds;
239:         }
240:         if (groupIds != null) {
241:             for (String id : groupIds) {
242:                 EntityGroupId entityGroupId = new EntityGroupId(toUUID(id));
243:                 EntityGroup entityGroup = checkEntityGroupId(entityGroupId, Operation.READ);
244:                 entityGroupIds.add(entityGroupId);
245:                 entityGroups.add(entityGroup);
246:             }
247:         }
248: 
249:         if (user.getId() == null && getCurrentUser().getAuthority() != Authority.SYS_ADMIN &&
250:                 (user.getCustomerId() == null || user.getCustomerId().isNullUid())) {
251:             if (!entityGroups.isEmpty() && entityGroups.get(0).getOwnerId().getEntityType() == EntityType.CUSTOMER) {
252:                 user.setOwnerId(new CustomerId(entityGroups.get(0).getOwnerId().getId()));
253:             } else if (getCurrentUser().getAuthority() == Authority.CUSTOMER_USER) {
254:                 user.setOwnerId(getCurrentUser().getCustomerId());
255:             }
256:         }
257: 
258:         if (getCurrentUser().getId().equals(user.getId())) {
259:             accessControlService.checkPermission(getCurrentUser(), Resource.PROFILE, Operation.WRITE);
260:         } else {
261:             checkEntityWithGroupIds(user.getId(), user, Resource.USER, entityGroupIds);
262:         }
263: 
264:         if (!accessControlService.hasPermission(getCurrentUser(), Resource.WHITE_LABELING, Operation.WRITE)) {
265:             String prevHomeDashboardId = null;
266:             boolean prevHideDashboardToolbar = true;
267:             if (user.getId() != null) {
268:                 User prevUser = userService.findUserById(getTenantId(), user.getId());
269:                 JsonNode additionalInfo = prevUser.getAdditionalInfo();

(Showing lines 200-269 of 864. Use offset=270 to continue.)
</content>
```

### 实际结果 · `read` · `call_02_lTuVpBlqD8Fp2NUPRYDk3418`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java</path>
<type>file</type>
<content>
195:     }
196: 
197:     @Override
198:     public User changeOwner(User user, EntityId targetOwnerId) {
199:         if (EntityType.CUSTOMER.equals(targetOwnerId.getEntityType())) {
200:             user.setAuthority(Authority.CUSTOMER_USER);
201:         } else if (EntityType.TENANT.equals(targetOwnerId.getEntityType())) {
202:             user.setAuthority(Authority.TENANT_ADMIN);
203:         } else {
204:             throw new DataValidationException("Invalid target owner id. Must be either CUSTOMER or TENANT!");
205:         }
206:         return saveUser(user.getTenantId(), user, false); // not validating because validator forbids authority change
207:     }
208: 
209:     @Override
210:     @Transactional
211:     public User saveUser(TenantId tenantId, User user) {
212:         return saveUser(tenantId, user, true);
213:     }
214: 
215:     @Override
216:     @Transactional
217:     public User saveUser(TenantId tenantId, User user, boolean doValidate) {
218:         return saveEntity(user, () -> doSaveUser(tenantId, user, doValidate));
219:     }
220: 
221:     private User doSaveUser(TenantId tenantId, User user, boolean doValidate) {
222:         log.trace("Executing saveUser [{}]", user);
223:         User oldUser = null;
224:         if (doValidate) {
225:             oldUser = userValidator.validate(user, candidate -> candidate.getAuthority() == Authority.SIMULATION_ENGINEER
226:                     ? tenantId : candidate.getTenantId());
227:         } else if (user.getId() != null) {
228:             oldUser = findUserById(tenantId, user.getId());
229:         }
230:         if (!userLoginCaseSensitive) {
231:             user.setEmail(user.getEmail().toLowerCase());
232:         }
233:         var evictEvent = new UserCacheEvictEvent(user.getTenantId(), user.getEmail(), oldUser != null ? oldUser.getEmail() : null);
234:         User savedUser;
235:         try {
236:             savedUser = userDao.saveAndFlush(user.getTenantId(), user);
237:             publishEvictEvent(evictEvent);
238:             if (user.getId() == null) {
239:                 countService.publishCountEntityEvictEvent(savedUser.getTenantId(), EntityType.USER);
240:                 UserCredentials userCredentials = new UserCredentials();
241:                 userCredentials.setEnabled(false);
242:                 userCredentials.setUserId(new UserId(savedUser.getUuidId()));
243:                 userCredentials.setAdditionalInfo(JacksonUtil.newObjectNode());
244:                 userCredentials = generateUserActivationToken(userCredentials);
245:                 userCredentialsDao.save(user.getTenantId(), userCredentials);
246:                 if (!user.getTenantId().isNullUid()) {
247:                     entityGroupService.addEntityToEntityGroupAll(user.getTenantId(), savedUser.getOwnerId(), savedUser.getId());
248:                 }
249:             }

(Showing lines 195-249 of 875. Use offset=250 to continue.)
</content>
```

## 工具调用 · `read`

调用 ID：`call_00_bxgpgZ9iHyLHiR7jS1Dn8107`

```text
{
  "file_path": "app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java",
  "limit": 65
}
```

### 实际结果 · `read` · `call_00_bxgpgZ9iHyLHiR7jS1Dn8107`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java</path>
<type>file</type>
<content>
1: // SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
2: // SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
3: // SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
4: package com.sconnect.server.dao.service.validator;
5: 
6: import org.springframework.beans.factory.annotation.Autowired;
7: import org.springframework.context.annotation.Lazy;
8: import org.springframework.stereotype.Component;
9: import com.sconnect.server.common.data.Customer;
10: import com.sconnect.server.common.data.EntityType;
11: import com.sconnect.server.common.data.StringUtils;
12: import com.sconnect.server.common.data.User;
13: import com.sconnect.server.common.data.id.CustomerId;
14: import com.sconnect.server.common.data.id.TenantId;
15: import com.sconnect.server.common.data.security.Authority;
16: import com.sconnect.server.dao.customer.CustomerDao;
17: import com.sconnect.server.dao.model.ModelConstants;
18: import com.sconnect.server.dao.service.DataValidator;
19: import com.sconnect.server.dao.tenant.TenantService;
20: import com.sconnect.server.dao.user.UserDao;
21: import com.sconnect.server.dao.user.UserService;
22: import com.sconnect.server.exception.DataValidationException;
23: 
24: @Component
25: public class UserDataValidator extends DataValidator<User> {
26: 
27:     @Autowired
28:     private UserDao userDao;
29: 
30:     @Autowired
31:     @Lazy
32:     private UserService userService;
33: 
34:     @Autowired
35:     private CustomerDao customerDao;
36: 
37:     @Autowired
38:     @Lazy
39:     private TenantService tenantService;
40: 
41:     @Override
42:     protected void validateCreate(TenantId tenantId, User user) {
43:         if (!user.getTenantId().getId().equals(ModelConstants.NULL_UUID)) {
44:             validateNumberOfEntitiesPerTenant(tenantId, EntityType.USER);
45:         }
46:     }
47: 
48:     @Override
49:     protected User validateUpdate(TenantId tenantId, User user) {
50:         User old = userDao.findById(user.getTenantId(), user.getId().getId());
51:         if (old == null) {
52:             throw new DataValidationException("Can't update non existing user!");
53:         }
54:         if (!old.getTenantId().equals(user.getTenantId())) {
55:             throw new DataValidationException("Can't update user tenant id!");
56:         }
57:         if (!old.getAuthority().equals(user.getAuthority())) {
58:             throw new DataValidationException("Can't update user authority!");
59:         }
60:         if (!old.getCustomerId().equals(user.getCustomerId())) {
61:             throw new DataValidationException("Can't update user customer id!");
62:         }
63:         return old;
64:     }
65: 

(Showing lines 1-65 of 132. Use offset=66 to continue.)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_00_KPJX9EZ6Y52XmIYXnFRJ3044`

```text
{
  "description": "查看数据校验基类实现",
  "command": "grep -n \"validate(\" app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/DataValidator.java | head -20"
}
```

### 实际结果 · `bash` · `call_00_KPJX9EZ6Y52XmIYXnFRJ3044`

```text
56:    public D validate(D data, Function<D, TenantId> tenantIdFunction) {
```

## 工具调用 · `read`

调用 ID：`call_00_ET_09lJgHFH7e19A6QB6ADf1122`

```text
{
  "file_path": "app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/DataValidator.java",
  "offset": 45,
  "limit": 40
}
```

### 实际结果 · `read` · `call_00_ET_09lJgHFH7e19A6QB6ADf1122`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/DataValidator.java</path>
<type>file</type>
<content>
45:     private static final String DOMAIN_REGEX = "^(((?!-))(xn--|_)?[a-z0-9-]{0,61}[a-z0-9]{1,1}\\.)*(xn--)?([a-z0-9][a-z0-9\\-]{0,60}|[a-z0-9-]{1,30}\\.[a-z]{2,})$";
46:     private static final Pattern DOMAIN_PATTERN = Pattern.compile(DOMAIN_REGEX);
47:     private static final String LOCALHOST_REGEX = "^localhost(:\\d{1,5})?$";
48:     private static final Pattern LOCALHOST_PATTERN = Pattern.compile(LOCALHOST_REGEX);
49:     private static final String NAME = "name";
50:     private static final String TOPIC = "topic";
51: 
52:     @Autowired @Lazy
53:     private ApiLimitService apiLimitService;
54: 
55:     // Returns old instance of the same object that is fetched during validation.
56:     public D validate(D data, Function<D, TenantId> tenantIdFunction) {
57:         try {
58:             if (data == null) {
59:                 throw new DataValidationException("Data object can't be null!");
60:             }
61: 
62:             ConstraintValidator.validateFields(data);
63: 
64:             TenantId tenantId = tenantIdFunction.apply(data);
65:             validateDataImpl(tenantId, data);
66:             D old;
67:             if (data.getId() == null) {
68:                 validateCreate(tenantId, data);
69:                 old = null;
70:             } else {
71:                 old = validateUpdate(tenantId, data);
72:             }
73:             return old;
74:         } catch (DataValidationException e) {
75:             log.error("{} object is invalid: [{}]", data == null ? "Data" : data.getClass().getSimpleName(), e.getMessage());
76:             throw e;
77:         }
78:     }
79: 
80:     protected void validateDataImpl(TenantId tenantId, D data) {
81:     }
82: 
83:     protected void validateCreate(TenantId tenantId, D data) {
84:     }

(Showing lines 45-84 of 296. Use offset=85 to continue.)
</content>
```

## 工具调用 · `read`

调用 ID：`call_00_n7sRoNYFFYEquSsjKi6L5827`

```text
{
  "file_path": "app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java"
}
```

### 实际结果 · `read` · `call_00_n7sRoNYFFYEquSsjKi6L5827`

```text
<path>/Users/chellyma/Documents/学习/大三学习/大三上/软件测试与质量保证/SE-Testing-Lab/app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java</path>
<type>file</type>
<content>
1: package com.sconnect.server.service.simulation;
2: 
3: import java.io.IOException;
4: import java.net.URI;
5: import java.net.http.HttpClient;
6: import java.net.http.HttpRequest;
7: import java.net.http.HttpResponse;
8: import java.net.http.HttpTimeoutException;
9: import java.time.Duration;
10: 
11: /** The endpoint comes from service configuration. Callers supply validated JSON. */
12: public final class SimulationClient {
13:     public static final class NotConvergedException extends IOException {
14:         public NotConvergedException() {
15:             super("Simulation did not converge");
16:         }
17:     }
18: 
19:     private final HttpClient client;
20:     private final URI endpoint;
21:     private final Duration requestTimeout;
22: 
23:     public SimulationClient(URI endpoint, Duration connectTimeout, Duration requestTimeout) {
24:         this.client = HttpClient.newBuilder().connectTimeout(connectTimeout).build();
25:         this.endpoint = endpoint;
26:         this.requestTimeout = requestTimeout;
27:     }
28: 
29:     public String run(String json) throws IOException, InterruptedException {
30:         HttpRequest request = HttpRequest.newBuilder(endpoint)
31:                 .timeout(requestTimeout)
32:                 .header("Content-Type", "application/json")
33:                 .header("Accept", "application/json")
34:                 .POST(HttpRequest.BodyPublishers.ofString(json))
35:                 .build();
36:         HttpResponse<String> response;
37:         try {
38:             response = client.send(request, HttpResponse.BodyHandlers.ofString());
39:         } catch (HttpTimeoutException e) {
40:             throw new HttpTimeoutException("Simulation service timed out");
41:         } catch (IOException e) {
42:             throw new IOException("Simulation service unavailable");
43:         }
44:         if (response.statusCode() == 422) {
45:             throw new NotConvergedException();
46:         }
47:         if (response.statusCode() != 200) {
48:             throw new IOException("Simulation service returned an unsuccessful response");
49:         }
50:         return response.body();
51:     }
52: }

(End of file - total 52 lines)
</content>
```

## 工具调用 · `bash`

调用 ID：`call_00_MTDNmJTwXlCpHE67LWvP9138`

```text
{
  "description": "列出本次验收证据文件",
  "command": "ls records/sprint-1/B1/20261214-completion/"
}
```

### 实际结果 · `bash` · `call_00_MTDNmJTwXlCpHE67LWvP9138`

```text
README.md
SHA256SUMS.txt
application-tests.exit
application-tests.txt
controller-green.exit
controller-green.txt
controller-red.exit
controller-red.txt
core-application.exit
core-application.txt
core-install-all.exit
core-install-all.txt
core-install.exit
core-install.txt
core-package.exit
core-package.txt
core-start-final.exit
core-start-final.txt
dao-testjar.exit
dao-testjar.txt
downstream_stub.py
http-downstream.exit
http-downstream.txt
http-live.exit
http-live.txt
http-recovery.exit
http-recovery.txt
install-attempt-image-failure.exit
install-attempt-image-failure.txt
install-data-repair.json
install-fresh-db-1.exit
install-fresh-db-1.txt
install-fresh-db-final.exit
install-fresh-db-final.txt
provision.exit
provision.txt
provision_live.py
verify_downstream.py
verify_sprint1.py
```

## 助手可见结论

以下为只读审计得到的验收点映射。仅核对代码、测试与作者记录；未改文件，未运行测试。

1. **角色分配**：只允许本租户管理员创建工程师；系统管理员、其他租户管理员、客户及工程师均被拒绝 → [UserController.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/UserController.java#L222-L229)、[UserDataValidator.java](app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java#L96-L99)、[UserServiceImpl.java](app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/user/UserServiceImpl.java#L225-L226)；负向单元测试 [UserRoleAssignmentTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/UserRoleAssignmentTest.java#L45-L57)、[SimulationEngineerValidatorTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/service/validator/SimulationEngineerValidatorTest.java#L44-L62)；实际创建租户和工程师的记录见 [README.md](records/sprint-1/B1/20261214-completion/README.md#L15) 与 `records/sprint-1/B1/20261214-completion/provision.txt` → **部分**（候选权限矩阵待 G0）。

2. **登录与令牌**：工程师角色进入 Authority，登录后 `/api/auth/user` 与注销允许该角色 → [Authority.java](app/deliverable/core/src/common/data/src/main/java/com/sconnect/server/common/data/security/Authority.java#L10)、[AuthController.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java#L76)、[AuthController.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/AuthController.java#L87)；JWT 往返单测 [SimulationJwtTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java#L29-L46)；真实登录记录见 [README.md](records/sprint-1/B1/20261214-completion/README.md#L13)、`provision.txt`、`http-live.txt` → **待独立验证**。

3. **租户边界**：运行身份从认证上下文获取，并检查有效租户；工程师必须属于当前租户且不能绑定客户；伪造的 `tenantId`、`userId` 被拒绝 → [SimulationController.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java#L38-L47)、[UserDataValidator.java](app/deliverable/core/src/dao/src/main/java/com/sconnect/server/dao/service/validator/UserDataValidator.java#L96-L99)；请求字段测试 [SimulationControllerTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java#L102-L108)；跨租户分配拒绝记录 [README.md](records/sprint-1/B1/20261214-completion/README.md#L14-L16) → **已实现**。

4. **运行接口**：仅工程师可调用 `/api/simulation/run`；core 以固定算例 JSON 调真实 S1，只投影公开字段 → [SimulationController.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java#L38-L75)、[SimulationClient.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java#L29-L50)；方法权限测试 [SimulationControllerTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java#L69-L100)；真实调用及数值见 [README.md](records/sprint-1/B1/20261214-completion/README.md#L17-L19)、`http-live.txt`、`http-recovery.txt` → **待独立验证**。

5. **参数**：仅接受 `{}` 或唯一固定 `caseId`；数组、标量、空体、额外字段及伪造字段在调用 S1 前拒绝 → [SimulationController.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java#L41-L47)；[SimulationControllerTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java#L102-L115)；非法输入实测 [README.md](records/sprint-1/B1/20261214-completion/README.md#L16) → **已实现**（负载倍率属 Sprint 2，[backend-sprint1.md](docs/backend-sprint1.md#L98-L99)）。

6. **超时**：连接超时 2s、完整请求超时 5s，可由配置或环境变量覆盖；请求超时映射 504 → [SimulationController.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java#L30-L35)、[SimulationClient.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java#L23-L43)、[SimulationControllerTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java#L131-L143)；配置表 [backend-sprint1.md](docs/backend-sprint1.md#L88-L92)；超时记录 [README.md](records/sprint-1/B1/20261214-completion/README.md#L56) → **待独立验证**（连接超时分支无直接样例）。

7. **错误处理**：未收敛 422、下游异常/坏结果 502、中断 503、超时 504，响应不转发下游细节 → [SimulationController.java](app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java#L48-L74)、错误表 [backend-sprint1.md](docs/backend-sprint1.md#L70-L82)；模块测试 [SimulationControllerTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java#L118-L143)；下游实测 [README.md](records/sprint-1/B1/20261214-completion/README.md#L18) → **部分**（错误体存在两种格式，统一封装待 G0；503 仅见作者记录）。

8. **既有角色兼容与回归**：新增角色不改变旧角色的校验；JWT 单测覆盖四角色 → [SimulationEngineerValidatorTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/dao/service/validator/SimulationEngineerValidatorTest.java#L65-L72)、[SimulationJwtTest.java](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationJwtTest.java#L32)；五类真实账号登录及恢复记录 [README.md](records/sprint-1/B1/20261214-completion/README.md#L13-L20) → **待独立验证**。

**缺口清单**
- **G0**：权限矩阵（系统管理员能否创建工程师、管理员能否运行或查询历史）与错误响应体定义未定；见 [backend-sprint1.md](docs/backend-sprint1.md#L3)、[backend-sprint1.md](docs/backend-sprint1.md#L82)、[03-backend.md](docs/team-plan/03-backend.md#L62)、[03-backend.md](docs/team-plan/03-backend.md#L70)；[requirements.md](docs/requirements.md#L3) 仍是待确认占位，无正式验收编号。
- **独立验证**：同学 4 系统测试、同学 5 部署/安全复现及既有管理员回归尚未完成（[03-backend.md](docs/team-plan/03-backend.md#L80-L91)）；真实 S1/账号链目前仅有同学 2 自记录；DSH 四角色真实会话缺失（[README.md](records/sprint-1/B1/20261214-completion/README.md#L65)）。
- **交付状态**：实现、测试、说明和证据均未提交或推送，`docs/backend-sprint1.md` 仍为未跟踪文件（[README.md](records/sprint-1/B1/20261214-completion/README.md#L5)、[backend-sprint1.md](docs/backend-sprint1.md#L101)）。原始证据保留在 `records/sprint-1/B1/20261214-completion/`。
