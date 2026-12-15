# Sprint 1 后端补齐与真实链路验收

> 后续补记：DSH 四角色真实任务已于 2026-12-15 补齐，主会话、三个子会话 ID、可见 Markdown 导出和独立模块回归见 [`../20261215-dsh/README.md`](../20261215-dsh/README.md)。本目录其余记录保持不变。

执行日期：2026-12-15（继续 12 月 14 日的本地工作）。

基线提交为 `946f90e`（`feat/8-simulation-client`，包含已提交的草稿 PR #10）。本目录中的实现、测试、文档和记录均为本次本地改动，未提交、未推送。关联任务为 [#8](https://github.com/k0mondor/SE-Testing-Lab/issues/8)。

## 本次结论

本地候选实现覆盖 Sprint 1 的固定算例、工程师角色、真实登录和服务端拒绝、参数检查、S1 真实调用、异常映射及恢复回归。权限矩阵和错误响应封装仍需 G0 确认，DSH 四角色真实会话仍缺，不能把本次记录写成整个 Issue #8 已验收。

| 验收项 | 结果 | 证据 |
|---|---|---|
| 工程师角色进入枚举、用户校验、激活、密码登录及 JWT | 通过；四角色 JWT 往返及五类真实账号登录均完成 | `application-tests.txt`、`provision.txt`、`http-live.txt` |
| 只有工程师可运行固定算例 | 通过；系统管理员、两个租户管理员、普通客户均被 403 拒绝，未登录/坏令牌/篡改令牌为 401 | `http-live.txt` |
| 角色分配和租户边界 | 通过；本租户管理员可创建、激活工程师；普通客户、系统管理员及其他租户管理员均不能分配 | `provision.txt`、`http-live.txt` |
| 伪造用户/租户字段及非法参数 | 通过；额外字段、伪造租户、未知算例、错误类型、数组、null、空体、坏 JSON 和非 JSON 类型均拒绝 | `controller-green.txt`、`http-live.txt` |
| core 调真实 S1 的数值 | 通过；空对象与显式固定算例均返回两节点、一线路；与同学 1 解析参考的电压/负载率绝对误差在约定容差内 | `http-live.txt`、上一轮 `s1-reference.json` |
| 不收敛、坏结果、服务错误、超时与脱敏 | 通过；真实 HTTP 链分别得到 422、502 或 504，响应不含内部地址、凭证或下游正文 | `http-downstream.txt` |
| 故障恢复 | 通过；恢复真实 S1 后无需重启 core，工程师再次运行得到 HTTP 200 和完整结果 | `http-recovery.txt` |
| 可启动 core 构建与模块回归 | 通过；application 模块四项测试共 12 项通过，boot jar 构建成功 | `application-tests.txt`、`core-application.txt` |
| DSH 四角色真实任务及可见会话导出 | 未完成；运行环境没有已配置的老师授权模型或真实会话，未补造记录 | 本说明及上一轮 `dsh-preflight.txt` |

## 实现范围

- `Authority` 新增 `SIMULATION_ENGINEER`；前端角色枚举和会话 scope 白名单接受该令牌。
- 用户校验要求工程师属于请求租户、无客户；控制器只允许本租户管理员分配该角色；JWT 继续按已有工厂签发和验签。
- `/api/simulation/run` 从安全上下文检查工程师和有效租户，只接受空对象或唯一固定算例，只向内部 S1 发送规范 JSON，只投影公开结果。
- 内部客户端使用连接超时和完整请求超时，区分 422 未收敛、非 200/422、超时、线程中断、坏 JSON 和无效指标；对外只返回固定错误码。
- 默认请求超时与 S1 临时契约对齐为 5 秒。连接默认 2 秒。没有新增表或迁移，角色保存在原 `authority` 字段。
- 说明见 [Sprint 1 后端接口与账号说明](../../../../docs/backend-sprint1.md)。

## 模块测试与构建

环境为 macOS arm64、Temurin JDK 25.0.2、Maven 3.9.14；隔离实例另用 PostgreSQL 16.16、CPython 3.13.2、pandapower 3.5.6 和同学 1 的真实 Waitress 入口。未使用 Docker 作为本次真实登录运行环境。

1. 新增空请求体测试后，先运行隔离控制器套件。`controller-red.txt` 记录 5 项中 1 项因 `JsonNode.size()` 空指针报错，退出码 1；这是有效功能红灯。修复先校验对象后，`controller-green.txt` 记录 6 项全部通过，含 422、503 脱敏和 504 超时。
2. 按仓库部署脚本生成 `dao:tests` 附属包，并在完整 application 模块中运行：

   ```sh
   mvn -B -ntp -f app/deliverable/core/src/application/pom.xml \
     -Dtest=SimulationControllerTest,SimulationJwtTest,UserRoleAssignmentTest,SimulationEngineerValidatorTest \
     -Dsurefire.failIfNoSpecifiedTests=false test
   ```

   `application-tests.txt` 记录 12 项通过、0 失败、0 错误、0 跳过，退出码 0：角色校验 3 项、角色分配拒绝 2 项、JWT 1 项、控制器 6 项。
3. 实际打包使用 `core-application.txt` 的 Maven 命令，生成 `application/target/sconnect-4.4.1-SNAPSHOT-boot.jar`。`core-application.exit` 为 0。首次 `core-package.txt` 失败于跳过测试编译后缺少 `dao:tests`，不是 Java 编译失败；按部署流程补齐后成功。构建默认不跑业务测试，因此构建成功与本目录的 12 项模块测试分开报告。

## 真实账号与真实 S1

执行方式见 `provision_live.py`、`verify_sprint1.py`、`downstream_stub.py`、`verify_downstream.py`。脚本只打印步骤和状态，不打印账号、密码、令牌或响应敏感内容。临时凭据文件权限设为 `0600`，验收结束已删除。

1. 在空 PostgreSQL 用仓库安装器创建 schema 与系统数据。首次安装因仓库已知的 `dashboards.json` 无效 Base64 失败；只对构建暂存目录运行 `deploy/repair-widget-images.mjs` 后，在新空库安装成功。原始应用资料未修改。见 `install-attempt-image-failure.txt`、`install-data-repair.json`、`install-fresh-db-final.txt`。
2. 启动隔离 core。第一次直接启动未传安装资源目录，创建租户时返回 500；显式传入已修复的构建数据目录后，同一代码创建租户、用户和激活链接成功。这一部署注意项已写入接口说明。最终服务启动记录见 `core-start-final.txt`。
3. `provision.txt` 记录随机生成并激活系统管理员、两个租户的管理员、普通客户和仿真工程师；五类账号均真实登录，令牌 profile 中的 authority 正确。
4. `http-live.txt` 共 56 条通过：普通/系统/租户管理员运行拒绝，跨租户角色分配拒绝，坏密码和令牌拒绝，非法输入拒绝，工程师两次真实运行及数值参考通过。
5. 停掉真实 S1 后，在同一端口启动本目录故障桩。`http-downstream.txt` 共 6 条通过：S1 422 和结果 `converged=false` 均映射 422；坏结果映射 502；含内部地址/伪凭证的 503 映射为不含敏感信息的 502；慢响应 5.01 秒得到 504。恢复真实 S1 后，`http-recovery.txt` 记录无需重启 core 即再次成功。

真实运行只监听回环端口。验收后 core、S1、桩进程和隔离 PostgreSQL 已正常停止，数据目录保留；没有清空既有数据库或容器卷。

## 保留的失败与缺失

- `controller-red.txt` 是有效 TDD 红灯，随后同一套件在 `controller-green.txt` 转绿。
- `core-package.txt`、`core-install.txt`、`core-install-all.txt` 和初次 `application-tests.txt` 保留构建/缓存问题：分别是缺少 `dao:tests`、沙箱禁止写 Maven 缓存、离线缺打包插件依赖、离线缺 Surefire JUnit 运行器。它们均未计作功能失败，依赖补齐后的最终结果单独保存。
- `install-attempt-image-failure.txt` 是环境/初始化数据问题；使用部署脚本已有修复后的结果单独保存，未修改原始资料。
- DSH 0.2.2-rc.5 与四个角色预设仍可加载，但本次机器没有老师授权的可用模型配置，也没有可恢复的真实主/子会话。本目录没有伪造 DSH 会话、角色交接或工具调用导出；任务 #8 的该项仍由真实会话补齐。
- 页面接入、独立系统测试、部署人员复现和组长 G0 审核不在同学 2 模块结论内。

## 文件校验

`SHA256SUMS.txt` 列出本目录证据文件的 SHA-256。退出码记录中，服务进程为人工停止故为 130；测试和脚本退出码以各自 `.exit` 文件为准。
