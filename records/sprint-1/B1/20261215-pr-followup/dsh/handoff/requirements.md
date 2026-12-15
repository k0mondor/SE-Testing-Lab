# B1-PR10-R1-20261215 需求复核交接

结论：PR #10 Review 第一~三、五节与 G0 v1 的核对点在本轮修订中均有对应实现、文档与既有证据，未发现阻断性缺项。本轮为只读核对，未运行测试、未调用 runner、未修改实现/测试/配置。

## 整改映射（8 条）

| # | 核对点 | 实现位置 | 已有证据 |
|---|---|---|---|
| 1 | 下游状态与受控业务码保留（PR §1） | `SimulationClient` 返回 `Response(statusCode, body)`，不再把非 200 折叠成同一种 `IOException`；`HttpTimeoutException` 与 `UnavailableException` 分开；核心侧 `DOWNSTREAM_CODES` 白名单并做状态-码配对 | `SimulationClientTest` 2/2：8 种状态正文原样、超时与连接失败区分；`focused-green.txt`、`application-tests-final.txt`（16/16，exit 0） |
| 2 | 对外映射 400/404/413/415/422、500→502、503→503、超时→504、坏 200→502；固定算例、默认 2s/5s、不重试 | `SimulationController.handle/mapResponse`；`POST /api/simulation/run`；构造默认 `http://simulation:8080/simulate`、2000/5000ms；单次调用；503 不解析下游正文 | `SimulationControllerTest`（状态映射、码错配、超时 100ms、中断恢复）；`http-downstream-g0.txt` 11 模式（含 500、mismatch、invalid-success、unavailable、slow 5.01s→504）；`http-live-g0.txt` 真实调用 |
| 3 | 成功体校验：caseId 一致、converged 为布尔真、对象集合恰为 BUS-SLACK/BUS-LOAD/LINE-1、ID 唯一、数值有限非布尔、空响应/非法 JSON/缺字段（PR §2） | `SimulationController.success/buses/lines/finiteNumber/hasExactFields/parseStrictJson`；对象字段精确、顺序不限、下游不得带 runId/诊断字段 | `rejectsEveryInvalidHttp200ShapeAsBadResponse`（24 例）；attempt2 曾暴露非法 200 被当成功（期望 502 实得 200），修复后 final 8/8；live `invalid-success`→502 |
| 4 | 请求体：4096 字节上限、重复键与额外字段拒绝、尾随内容拒绝、仅 application/json（PR §4/G0） | `handle` 先判 4096；`STRICT_DUPLICATE_DETECTION` + 单字段对象 + 尾随 token 拒绝；`isJson` 仅 application/json；`{}`/空/错类型/伪造 tenantId、userId 均 400 | 单测 `enforcesExactly4096RequestBytes`、`requestAcceptsOnlyTheExactKnownCaseObject`、`acceptsOnlyApplicationJsonMediaType`；live 4096 通过/4097→413、重复键与额外 tenant 字段→400、text/plain→415 |
| 5 | 安全 error 体，不返回下游原文、堆栈、内部地址（PR §1） | `ErrorSpec` 固定状态/code/message；500/503/其他状态不转发下游正文；异常信息不回传前端 | 单测 `assertError` 断言仅含 `error` 且无 `http://`/secret/内部域名；`verify_g0*.py` marker 检查；`http-live-g0.txt`（400/404/415/413）与 `http-downstream-g0.txt`（422 等）code/message |
| 6 | UUID runId：每次受理独立、日志关联、下游不得自带（PR §4/G0） | `UUID.randomUUID()`（v4）；受理/完成日志带 runId；成功体精确字段拒绝下游 runId | 单测 UUID 解析且两次不同；live 两次 runId 符合 v4 正则且不同 |
| 7 | PR §3 角色权限：新增 SIMULATION_ENGINEER；仅本租户管理员创建、无客户；仅工程师可运行；身份取自令牌；保留既有角色逻辑；升级说明 | `Authority` 追加值 3；`UserController.saveUser` 限本租户管理员；`UserDataValidator` 要求当前租户且无客户；`UserServiceImpl` 用租户上下文校验；`AuthController` 放行自身身份/注销；`webconsole` 枚举与会话校验；`SimulationController` `@PreAuthorize` 仅工程师+有效租户；`docs/backend-sprint1.md` 角色矩阵、账号准备、兼容说明（authority 为原字符串列，无需建表/清库迁移） | `UserRoleAssignmentTest` 2/2、`SimulationEngineerValidatorTest` 3/3、`SimulationJwtTest` 1/1；`http-live-g0.txt`：真实密码登录、SYS_ADMIN/TENANT_ADMIN/CUSTOMER 403、匿名 401、工程师 200；`provision-live.txt` 账号准备输出；G0 权限矩阵 |
| 8 | PR §5 过程记录与文档：失败→修复→回归，DSH 缺失如实说明 | `docs/backend-sprint1.md` 与 G0 v1 对齐；新测试已登记 `app/script/test/run.sh` 与 `app/script/test/README.md` | `red-contract.txt`（旧控制器 3 项失败：404、503、坏 200）；`application-tests-green-attempt1.txt`（测试代码编译错，非实现）；`application-tests-attempt2.txt`（实现缺陷）；`application-tests-green.txt` 15/15、`application-tests-final.txt` 16/16；原 PR 开发阶段 DSH 记录缺失未伪造 |

## 仍缺项 / 未验证范围

- 页面与部署链路不在本轮证据：U1-b 真实页面调用（等待 10s、清空旧表、重试、422 展示）、Compose（simulation 服务名/仅内部网络/无宿主端口、`SIMULATION_*` 环境变量）、两个不同租户工程师各自运行均未验证（G0 R06/R07）。
- 401/403 仅 live 断言状态码，未核对“平台认证/权限错误体”结构；下游 401/403/502/504 未逐一注入，由“其他状态→502”通用分支覆盖（单测 201/418、live `other`）。
- 角色成功创建路径仅见 `provision-live.txt` 的“账号可登录”输出，未保留本租户管理员经 HTTP 成功创建工程师的原始请求/响应；已有账号角色变更规则与 SYS_ADMIN 之外的写入入口未直接覆盖。
- 4096 上限在完整读入正文后判定，远超 4096 或慢速上传未测；非 JSON 媒体类型同样先读入正文（不影响已测契约）。
- 原 PR 开发阶段缺 DSH 主子会话无法补齐；本轮整改的 developer/tester 交接、DSH 会话导出与汇总尚未归档（本文件为 requirements 交接）；PR 要求的“后续开发安排及预计完成时间”需项目经理在 PR 回复。
- 本轮按要求未调用 runner，仅保留命令原始输出，无 state/events；`red/G0ContractRedTest.java` 针对旧控制器签名（`run(JsonNode)`），不能对当前代码重跑，绿侧以仓库新测试为准。
