# PR #10 审查整改与 G0 v1 复验

> 后续记录：PR #10 第二轮 Review 指出的完整正文总超时和纯空白 caseId 已在 [`../20261216-review-r2/README.md`](../20261216-review-r2/README.md) 修复并完成第三次 DSH 复验。本目录记录保持原样。

日期：2026-12-15。基线：本地提交 `946f90e` 上的未提交 Sprint 1 实现；本目录所有改动仍未提交、未推送。

## 依据

- [PR #10 审查反馈](pr10-feedback.json)：下游异常分类、成功响应校验、G0 权限与接口确认、回归测试和 DSH 过程记录。
- [G0 需求与验收](g0-requirements.md)、[G0 架构与接口](g0-architecture.md)：组长 `docs/g0-simulation-v1` 分支的 2026-12-15 v1 基线。
- [更新后的后端说明](../../../../docs/backend-sprint1.md)。

## 针对审查意见的修改

1. **保留下游状态与受控码**：`SimulationClient` 不再把所有非 200 折叠为同一 `IOException`，返回 `Response(statusCode, body)`；超时保留 `HttpTimeoutException`，其他连接失败为 `UnavailableException`。控制器只接受白名单业务码并按状态与码配对，500 和未知/错配响应统一为 502，503 单独保持 503，连接失败为 503、超时为 504，不转发下游正文。
2. **严格成功体校验**：HTTP 200 必须恰含 `caseId/converged/buses/lines`，`converged` 为布尔真，节点恰为 `BUS-SLACK`、`BUS-LOAD`，线路恰为 `LINE-1`，ID 唯一且不裁剪，数值有限且非布尔；空体、非法 JSON、缺/多字段、重复或错误 ID、错误数值及 200 `converged=false` 均为 `502 SIMULATION_BAD_RESPONSE`，不返回部分成功数据。
3. **G0 入口契约**：只接受 `application/json` 和精确对象 `{"caseId":"two-bus-20kv-v1"}`；`{}`、额外字段、重复 JSON 键、尾随内容、错误类型、非 JSON 和超 4096 字节均拒绝。每次受理生成独立 UUID v4 `runId`，随成功响应返回并记录到 core 日志，不传给下游。
4. **安全统一错误体**：控制器产生的错误统一为 `{"error":{"code":"...","message":"..."}}`，消息来自固定安全表；认证 401、权限 403 沿用平台错误体。404 未知算例、413 过大、415 格式、422 未收敛、502 计算失败、503 不可用、504 超时均与 G0 一致。
5. **角色与升级**：G0 确认仅本租户管理员创建工程师、仅工程师运行、管理员与普通用户无默认运行权限；实现保持该矩阵。`authority` 是原字符串列，不需要建表或清库迁移。

## 红灯到绿灯

- 修订前的 G0 契约红灯：[red-contract.txt](red-contract.txt) / [退出码 1](red-contract.exit)。旧实现的 3 项契约测试均失败：未知算例返回 400（应为 404）、下游 503 被折叠为 502（应为 503）、重复节点 ID 的 200 被当成功（应为 502）。
- 修订后的隔离契约 [focused-green.txt](focused-green.txt)：`SimulationControllerTest` 8 项、`SimulationClientTest` 2 项，共 **10/10 通过**，退出码 0。
- 完整 application 定向回归 [application-tests-final.txt](application-tests-final.txt)：Controller 8、Client 2、JWT 1、角色分配 2、校验器 3，共 **16/16 通过**，0 失败/错误/跳过，退出码 0。
- 更新后的 boot jar 构建 [core-package.txt](core-package.txt)，退出码 0。未将构建成功计作测试通过。

构建和测试期间的辅助断言/依赖问题分别保留在 `application-tests-green-attempt1.txt`、`application-tests-attempt2.txt` 等文件，均没有计作功能通过或需求缺陷。

## 真实环境复验

- **真实账号与真实 S1**：[http-live-g0.txt](http-live-g0.txt)，退出码 0。系统管理员、租户管理员、普通客户为 403，匿名 401；工程师真实密码登录后两次运行均 200，`runId` 为不同 UUID v4，节点/线路集合及数值满足独立参考容差；`{}`、额外租户字段、重复字段、坏 JSON、空体均返回 400 `INVALID_INPUT`；未知算例 404、非 JSON 415、4096 字节接受、4097 字节 413；全部错误体均为安全 `error` 结构。
- **下游故障注入**：[http-downstream-g0.txt](http-downstream-g0.txt)，退出码 0。通过真实 core 认证链分别验证下游 400→400、404→404、413→413、415→415、422→422、状态/码不匹配和 500→502、无效 200→502、其他 201→502、503→503、慢响应 5.01 秒→504。响应均脱敏且不含内部地址、标记或成功数据。
- 运行只使用回环地址、全新隔离数据库和随机测试凭据；验收后 core、S1、故障桩和 PostgreSQL 均停止，临时凭据已删除。原始应用资料和旧记录未改动。

## 第二次 DSH 真实复核

第一次 DSH 记录完整保留在 [`../20261215-dsh/`](../20261215-dsh/README.md)。代码改完后使用同一已授权 DSH 和工作区建立**新任务、新主会话**，没有续写或覆盖第一次会话：

| 角色 | Agent 预设 | 新会话 ID | 可见事件数 | 导出 |
|---|---|---|---:|---|
| 项目经理（主会话） | `project-manager` | `session-ef83e63e-63e7-4d97-956c-fcbe59fd7d41` | 61 | [project-manager.md](dsh/sessions/project-manager.md) |
| 需求分析师 | `requirements-analyst` | `1303d5b7-a91b-4cf9-b6f9-4a65607fc535` | 82 | [requirements.md](dsh/sessions/requirements.md) |
| 开发工程师 | `developer` | `384d53ac-feae-4b51-b9b3-443b5ed3a3b7` | 75 | [developer.md](dsh/sessions/developer.md) |
| 测试工程师 | `test-engineer` | `96610625-f23e-4f87-81df-250c59c57337` | 38 | [tester.md](dsh/sessions/tester.md) |

关系、模型、来源哈希见 [dsh/sessions/index.json](dsh/sessions/index.json)，导出工具见 [export_sessions.py](../20261215-dsh/export_sessions.py)。新主会话实际创建了三个子 Agent；可见导出仅保留用户/父 Agent 输入、助手可见正文、工具参数与实际结果，排除模型内部 reasoning 和凭证。主会话工具调用 27 对、需求 39 对、开发 35 对、测试 17 对，均有实际结果。

DSH 独立结论与产物：

- [项目经理报告](dsh/REPORT.md)：8 条整改均有对应实现/证据，独立复跑无功能失败，未发现阻断缺陷。
- [需求交接](dsh/handoff/requirements.md)：将 PR Review §1–§5 与 G0 逐项映射到代码、测试和实测；页面、Compose 与同学 4/5 的独立验收仍不在本模块结论内。
- [开发交接](dsh/handoff/developer.md)：只读审查客户端、控制器、本轮测试和说明，未发现阻断缺陷；记录了 >16 MiB 由平台既有过滤器提前返回 413 平台文本的非阻断边界，以及未独立复跑范围。
- [测试交接](dsh/handoff/tester.md)及 [原始输出](dsh/tester/executions.json)：独立复跑 focused **10/10**、application **16/16**，退出码均为 0；首跑 Git 环境告警单列，清除环境变量后复跑无告警且结果一致。

## 仍保留的限制

- G0 已确认，但真实页面 U1-b、Compose 冷启动/内部网络、同学 4 独立系统测试和同学 5 部署/安全复验仍由对应成员完成。
- 平台全局 `PayloadSizeFilter` 在正文超过 16 MiB 时先于控制器返回平台 413 文本；核心端点的 4097 字节至 16 MiB 返回仿真安全 413。该平台级边界已写入接口说明并由第二次 DSH developer 标注为非阻断残余。
- PR 回复中的后续排期与预计完成时间需结合前端/部署进度填写；本目录只形成本地整改证据，尚未提交或推送。
