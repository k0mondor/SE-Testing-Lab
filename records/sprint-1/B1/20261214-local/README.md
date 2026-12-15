# Sprint 1 核心后端阶段记录

> 后续补齐记录见 [`../20261214-completion/README.md`](../20261214-completion/README.md)。本文件保留首次阶段的原始结论；当时尚未执行的真实登录之后已经完成，控制器默认请求超时也在补齐工作中按 S1 临时契约从 10 秒调整为 5 秒。本文件其余失败和未完成说明作为历史现场保留。

任务 #8，代码基线 946f90e，执行目录为仓库根。此次新增实现仅在本地工作区。项目经理、需求分析、开发、测试四个 DSH 会话尚无可核验的 ID 或导出。下面记录来自实际终端和源码，不代替 DSH。

## 接口与角色（本地候选约定，待 G0 核对）

仅租户管理员使用原有用户创建流程为本租户新建 SIMULATION_ENGINEER。原有账号保持原角色。工程师绑定有效租户，无 customerId。用户表 authority 是 varchar(255)，本次无需建表或清库。前端角色枚举与 JWT scope 同名。既有登录签发、刷新令牌和租户解析沿用。工程师可查自己的 /api/auth/user 并注销，仿真功能没有授予其他资源管理权限。

使用租户管理员身份 POST /api/user?sendActivationMail=false，JSON 示例为
`{"email":"engineer@example.invalid","authority":"SIMULATION_ENGINEER"}`，实际测试替换为组内测试地址。保存返回的用户 ID，通过既有用户管理激活链接设置密码，或启用已配置的激活邮件。用该账号 POST /api/auth/login，再用返回的访问令牌请求 core；归档时只保存角色、状态和脱敏结果。普通客户账号不能创建工程师。系统管理员、租户管理员和普通客户没有仿真运行权限。待组长确认该权限矩阵。

前端向 core POST /api/simulation/run。Content-Type 为 application/json，默认固定算例接受空对象 {}，也允许仅提交 {"caseId":"two-bus-20kv-v1"}。身份取自登录上下文。倍率、用户、租户和其他字段一律拒绝。请求只执行一次，不自动重试。内部服务按同学 1 的 PR #12 接收 POST /simulate，JSON 为 {"caseId":"two-bus-20kv-v1"}。结果示例（仅说明字段）：

```json
{"caseId":"two-bus-20kv-v1","converged":true,"buses":[{"id":"b1","voltagePu":1.02}],"lines":[{"id":"l1","loadingPercent":42.3}]}
```

数值单位分别为 p.u. 和 %。本地采用前端 PR #6 的结果字段。S1 返回 422 时，core 返回 422 NOT_CONVERGED；其他非 200 下游状态统一返回 502。成功响应须包含匹配的 caseId、收敛标志与数值结果。错误响应以 code 标明原因。非法输入 400，未登录或无效令牌由既有认证入口拒绝，角色或租户无权 403，下游不可用或结果不合法 502，线程中断 503，超时 504。连接配置 simulation.endpoint（默认 http://simulation:8080/simulate）、simulation.connect-timeout-ms（2000）、simulation.request-timeout-ms（10000）。部署容器应通过内部网络访问 S1。已取得并验证 S1 本地真实服务，组长仍需确认正式 G0。

## 验证与交接

- AuthorityCheck.java 首次编译成功、执行因角色缺失退出 1，见 role-red.txt。增加角色后原测试退出 0，见 role-green.txt。覆盖枚举解析及两项既有角色回归，未覆盖真实登录。
- SimulationClientCheck 重新编译并执行退出 0，见 client-regression.txt。覆盖 HTTP 200、脱敏 503 和读取超时，使用随机回环端口模拟下游。
- SimulationControllerTest 包含结果投影、未收敛、错误响应、非法字段、无租户和调用次数检查。Spring 方法安全代理验证三个无权角色、无效租户和工程师角色。controller-tests.txt 记录四项测试通过；真实登录另需运行脚本。
- verify_live.py 使用 CORE_URL 和 CUSTOMER、ADMIN、ENGINEER 各自的 _EMAIL、_PASSWORD 环境变量。运行 python3 records/sprint-1/B1/20261214-local/verify_live.py。仅用于已获授权的课程测试账号；输出不打印响应内容、账号或令牌。此次未执行真实账号登录。
- 交接：前端接上述路径并处理 422；同学 1 核对内部路径、请求、未收敛表达与结果字段；同学 4 准备三种账号；同学 5 配置内部地址和超时；组长确认 G0。无对外提交。


## 本次复跑命令

在仓库根目录执行 `bash records/sprint-1/B1/20261214-local/run-focused.sh`。脚本从工作区复制实际控制器、客户端、测试，按工程 BOM 指定的 Spring/Jackson 版本独立编译。设置 S1_ENDPOINT 后还会检查真实服务的对象标识和数值容差。完整工程测试命令为 `mvn -B -ntp -f app/deliverable/core/src/pom.xml -pl application -am -Dtest=SimulationControllerTest -Dsurefire.failIfNoSpecifiedTests=false test`。maven-offline.txt 和 maven-online.txt 分别记录首次离线缺少 BOM 和联网下载 bcutil 握手失败。未将依赖下载失败计入红灯。

DSH 安装命令为 `npm install --prefix agent-team/.runtime node@24.23.0 @deepseek-ai/dsh@0.2.2-rc.5 --no-audit --no-fund`，退出 0。已用项目 team.patch.yml 执行 web --dump-config 并只归档角色名称与版本，见 dsh-preflight.txt。没有已配置的老师授权模型会话。账号接入及完整页面联调需接续验证；PR #6 当前只提供预览组件，前端负责人还需将其接入工程师路由。

## 真实 S1 模块联调

2026-12-14 从上游 PR #12 的 e76c589ed5587c8dfde65b47b7426102fc86ecea 提取 simulation 到独立临时目录。按该提交 requirements.txt 和 CPython 3.13.2 安装成功。使用真实 waitress、pandapower 和回环 HTTP，由本次 Java 控制器调用 S1。s1-integration.txt 记录 4 项模块测试加 1 项真实服务测试全部通过。两节点电压分别为 1.0 和 0.9991989968543008 p.u.，线路负载率为 30.16272930776498%。按 S1 reference.py 解析解核对，电压容差 1e-8 p.u.、负载率容差 1e-5 个百分点。此测试直接调用 Java 控制器入口，未加载完整 Spring Boot 实例、账号数据库或网页。

复跑：从上文 PR 提取 app/deliverable/productservices/simulation，保持目录名 simulation；在独立 Python 3.13.2 环境安装 requirements.txt。将 PYTHONPATH 设为 simulation 的父目录，在仓库根目录用该解释器运行本目录的 run-s1.py。参考值来自同一提交 reference.py 输出，见 s1-reference.json。

角色检查用 javac 编译工作区 Authority.java 和本目录 AuthorityCheck.java，再以 java 运行 AuthorityCheck。首次失败与最终输出均已保存。客户端独立回归同理编译 SimulationClient.java 与 records/sprint-1/B1-b/20261214-client/SimulationClientCheck.java 后运行 SimulationClientCheck。工作目录为仓库根。完整 core 账号验收需可登录的已初始化实例。Docker 当前为 arm64，内存约 7.65 GiB，无既有课程数据卷。

## 真实 JWT 签发与解析

SimulationJwtTest 使用工程 JwtTokenFactory、SecurityUser 和已编译的 common/data，以本次运行随机生成的测试密钥签发和解析 token。四种角色均保留 userId、tenantId、authority 与 Spring authority，另一把测试密钥无法验签。未输出令牌及密钥。设置存储、权限存储使用测试替身，测试不包含密码认证、用户持久化及实际登录。jwt-test.txt 记录 1 项通过。正式模块复跑时将 -Dtest 改为 SimulationControllerTest,SimulationJwtTest。
