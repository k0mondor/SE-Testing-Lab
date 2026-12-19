# requirements 交接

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
