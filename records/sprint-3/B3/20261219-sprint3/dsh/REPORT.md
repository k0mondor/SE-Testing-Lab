# B3-DSH-20261219 实现后独立审计与证据核对报告

日期：2026-12-19；范围：Issue #42 Sprint 3 多算例后端候选实现（R11/R12）。本任务未修改源码、测试、文档、配置或旧记录，未提交/推送，未调用 runner、未制造 red/green。

## 结论

后端候选实现未发现阻断缺陷，可作“有条件通过”：指定 6 类模块测试独立复跑 34/34 通过；父证据显示全量 56/56、真实 HTTP 链路及 PostgreSQL 空库/升级/约束链路已由父任务验证。但仍需裁定未知模型 404/400 冲突，官方 S1 尚未合入，Docker、页面/拓扑、系统验收等未完成，不能视为最终验收。

## 独立复跑（仅 tester 实测）

- 命令：`GIT_CONFIG_COUNT=0 mvn -o -B -ntp -nsu -f app/deliverable/core/src/application/pom.xml -Dtest=SimulationMulticaseControllerTest,SimulationHistoryControllerTest,SimulationHistoryServiceTest,SimulationHistorySchemaTest,SimulationControllerTest,UnreadableRequestBodyHandlerTest -Dsurefire.failIfNoSpecifiedTests=false test`
- cwd：仓库根；2026-12-19T15:34:44+0800 至 15:35:09+0800，耗时 25 s；退出码 **0**，BUILD SUCCESS。
- 结果：**Tests run: 34, Failures: 0, Errors: 0, Skipped: 0**。仅执行一次。
- 原始记录：`records/sprint-3/B3/20261219-sprint3/dsh/tester/run-meta.txt`、`module-tests.stdout.txt`、`module-tests.stderr.txt`（仅 JVM 警告）；审阅说明见同目录 `report.md`。本次未复跑其余 7 个已注册测试类或全量 56 项回归。

## 需求与实现审计

- R11/R12 八项后端范围均能映射到实现与父证据：two-bus 兼容（`SimulationController.java:216-232,307-324`）、three-bus 范围/双负荷（`:234-274`）、仅转发规范字段（`:174-179`）、buses/lines 严格校验（`:307-324,347-385`）、成功/失败快照、旧历史结构兼容、空库/升级/幂等（`V4_4_3_0Migration.java`、`schema-entities.sql:1389-1412`、`upgrade/lts/4.4.3.0/schema_update.sql`）、tenant+user 权限隔离。
- 需求冲突：`docs/sprint-3-simulation.md:25` 要求未知模型 400，`docs/simulation-contract-v2.md:30,59` 与 G0 回归要求普通未知 caseId 404。现实现（`SimulationController.java:246-251`）保留普通未知 404，对携带 `loads` 或畸形多算例请求返回 400，已在 `docs/backend-sprint3.md:25` 登记，待组长裁定。
- 实现审查未发现阻断缺陷；主要非阻断风险：历史保存路径不拒绝 `NULL_UUID` 而查询路径拒绝（`SimulationHistoryService.java:29-45,79-84`）；服务与 DB 只约束快照非空/长度，不校验 JSON 语义；下游受控错误体超过 4096 字节时会落为 502（`SimulationController.java:418-428`）。
- 缺失测试：迁移以文本断言为主、Jdbc DAO 无自动化测试；三节点超时、旧/新记录混排、512 字节快照边界及受控历史结果错误码未覆盖。

## 父证据核对（仅审阅，未独立复跑）

- 模块：`module-tests.txt` 记录 56 run / 0 失败，目标 6 类小计 34 与本次一致；`red.txt` 为目标功能有效红灯（6 run / 5 failures）。`registered-java-suite.txt` 仅有套件名与“all suites passed”，无计数和退出码。
- HTTP/参考服务：`http-verification.txt` 有 160 条 PASS 行，末行称 183 checks；`http-evidence.json` 的 183 项为名称清单、无逐项状态。脚本汇总子步骤并以失败即中止断言，故 183 是脚本级声明而非 183 条独立文本记录；未发现数值矛盾。该证据使用临时 `reference_service.py`，非官方 S1。
- 真实 HTTP 证据未覆盖真实 401/403、504 超时、502 非法下游体；这些目前仅由模块/mock 测试覆盖。T12 页面拓扑、刷新还原、换号交互无后端证据。
- PostgreSQL/迁移：空库、4.4.2 旧库升 4.4.3.0、旧记录保留、约束直测链路文件齐全；`upgrade-retry.txt` 记录再次 Apply 4.4.3.0，但 README 所称重放后版本/行数/内容复核查询未单独留存，属证据缺口。
- `README.md` 存在；其第 69 行引用的 `dsh/README.md` 当前缺失，四角色复核记录未归档。

## 未完成与未验证边界

- 官方同学 1 的三节点 S1 尚未合入；临时 pandapower 参考服务不能记为 S1 交付或同学 4 独立数值验收，正式接入后需复验。
- 真实 HTTP、PostgreSQL、4.4.3 迁移/空库/重放、pandapower 参考服务及 183 项检查仅为父证据审阅，本任务未重跑、未连接真实服务；全量 56 项回归未独立复跑。
- Docker/Windows 部署、前端页面拓扑与刷新/账号切换、性能/高可用/安全、系统验收均未完成；正式验收需在冲突裁定、S1 接入及上述验证完成后进行。
