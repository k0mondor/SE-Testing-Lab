# requirements 交接（只读审计）

任务 ID：B1-DSH-20261215。仅核对代码、测试与作者记录；未改文件，未运行测试。

## 验收点映射

1. **角色分配**：只允许本租户管理员创建工程师；系统管理员、其他租户管理员、客户及工程师均被拒绝 → `UserController.java:222-229`、`UserDataValidator.java:96-99`、`UserServiceImpl.java:225-226`；负向单元测试 `UserRoleAssignmentTest.java:45-57`、`SimulationEngineerValidatorTest.java:44-62`；实际创建租户和工程师的记录见 `records/sprint-1/B1/20261214-completion/README.md:15` 与 `provision.txt` → **部分**（候选权限矩阵待 G0）。

2. **登录与令牌**：工程师角色进入 Authority，登录后 `/api/auth/user` 与注销允许该角色 → `Authority.java:10`、`AuthController.java:76,87`；JWT 往返单测 `SimulationJwtTest.java:29-46`；真实登录记录见 `README.md:13`、`provision.txt`、`http-live.txt` → **待独立验证**。

3. **租户边界**：运行身份从认证上下文获取，并检查有效租户；工程师必须属于当前租户且不能绑定客户；伪造的 `tenantId`、`userId` 被拒绝 → `SimulationController.java:38-47`、`UserDataValidator.java:96-99`；请求字段测试 `SimulationControllerTest.java:102-108`；跨租户分配拒绝记录 `README.md:14-16` → **已实现**。

4. **运行接口**：仅工程师可调用 `/api/simulation/run`；core 以固定算例 JSON 调真实 S1，只投影公开字段 → `SimulationController.java:38-75`、`SimulationClient.java:29-50`；方法权限测试 `SimulationControllerTest.java:69-100`；真实调用及数值见 `README.md:17-19`、`http-live.txt`、`http-recovery.txt` → **待独立验证**。

5. **参数**：仅接受 `{}` 或唯一固定 `caseId`；数组、标量、空体、额外字段及伪造字段在调用 S1 前拒绝 → `SimulationController.java:41-47`；`SimulationControllerTest.java:102-115`；非法输入实测 `README.md:16` → **已实现**（负载倍率属 Sprint 2，`docs/backend-sprint1.md:98-99`）。

6. **超时**：连接超时 2s、完整请求超时 5s，可由配置或环境变量覆盖；请求超时映射 504 → `SimulationController.java:30-35`、`SimulationClient.java:23-43`；`SimulationControllerTest.java:131-143`；配置表 `docs/backend-sprint1.md:88-92`；超时记录 `README.md:56` → **待独立验证**（连接超时分支无直接样例）。

7. **错误处理**：未收敛 422、下游异常/坏结果 502、中断 503、超时 504，响应不转发下游细节 → `SimulationController.java:48-74`、错误表 `docs/backend-sprint1.md:70-82`；模块测试 `SimulationControllerTest.java:118-143`；下游实测 `README.md:18` → **部分**（错误体存在两种格式，统一封装待 G0；503 仅见作者记录）。

8. **既有角色兼容与回归**：新增角色不改变旧角色的校验；JWT 单测覆盖四角色 → `SimulationEngineerValidatorTest.java:65-72`、`SimulationJwtTest.java:32`；五类真实账号登录及恢复记录 `README.md:13-20` → **待独立验证**。

## 缺口清单

- **G0**：权限矩阵（系统管理员能否创建工程师、管理员能否运行或查询历史）与错误响应体定义未定；见 `docs/backend-sprint1.md:3,82`、`docs/team-plan/03-backend.md:62,70`；`docs/requirements.md:3` 仍是待确认占位，无正式验收编号。
- **独立验证**：同学 4 系统测试、同学 5 部署/安全复现及既有管理员回归尚未完成（`docs/team-plan/03-backend.md:80-91`）；真实 S1/账号链目前仅有同学 2 自记录；DSH 四角色真实会话缺失（`records/sprint-1/B1/20261214-completion/README.md:65`）。
- **交付状态**：实现、测试、说明和证据均未提交或推送，`docs/backend-sprint1.md` 仍为未跟踪文件（`README.md:5`、`docs/backend-sprint1.md:101`）。原始证据保留在 `records/sprint-1/B1/20261214-completion/`。
