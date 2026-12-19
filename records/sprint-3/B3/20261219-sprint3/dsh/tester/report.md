# B3-DSH-20261219 tester 独立复跑与父证据审阅

## 独立复跑（tester 实测）

- 命令：见 `run-meta.txt`（指定 6 个测试类，`GIT_CONFIG_COUNT=0 mvn -o -B -ntp -nsu … test`）。
- cwd：仓库根；起止：2026-12-19T15:34:44+0800 ~ 15:35:09+0800，耗时 25 s；真实退出码 **0**，BUILD SUCCESS。
- 结果：**Tests run 34, Failures 0, Errors 0, Skipped 0**。分类：MulticaseController 6、HistoryController 4、HistoryService 6、HistorySchema 2、SimulationController 13、UnreadableRequestBodyHandler 3。
- 原始输出：`module-tests.stdout.txt`（57 KB，含完整 Maven 日志）、`module-tests.stderr.txt`（仅 JDK Unsafe/JVM 警告，非失败）。仅执行一次。
- 说明：本条仅覆盖 6 个测试类；父证据的 56 项全量回归与其余 7 类未由 tester 复跑。

## 父证据审阅（仅审阅，未独立复跑）

已审阅：README.md、http-verification.txt、http-evidence.json、fresh-schema.txt、upgrade-before.txt、upgrade-migration.txt、upgraded-schema.txt、upgrade-retry.txt、database-constraints.txt、stored-history.txt、module-tests.txt、registered-java-suite.txt、red.txt，并核对父脚本 verify_sprint3.py 的记录方式。

- **README.md**：根目录存在（10.5 KB）；第 69 行引用的 `dsh/README.md` 当前不存在，仅见 tester 新建目录。
- **HTTP**：http-verification.txt 有 160 条 `PASS` 行，末行声称 183 checks；http-evidence.json 的 `checks` 为 183 个名称字符串，无逐项通过/状态字段。差异来自脚本将部分细粒度 `STEPS`（快照、各节点电压/线路负载）并入打印行；另有若干硬 `raise` 断言（快照不一致、电压/负载误差、createdAt 窗口）不计入 183。故“183 PASS”依据是脚本遇失败即中止并正常收尾，文本日志未逐项列出 183 条；未发现矛盾数值。`maxReferenceErrors`（2.22e-16 pu、4.65e-12 百分点）与摘要一致。
- **持久化**：stored-history.txt 总计 11 行（两节点 2、三节点 9），与 HTTP 摘要的 A1 10 条 + B1 1 条一致；load_factor/loads_json 互斥、失败行 result 空均可见。
- **迁移**：upgrade-before（4.4.2、无 loads_json、2 条旧数据）→ upgrade-migration（10 个迁移、4.4.2.0→4.4.3.0、Applied 4.4.3.0）→ upgraded-schema（4004003000、列/约束/索引、旧行保留）链条完整；fresh-schema 同版本同约束。upgrade-retry 仅保存“再次 Apply 并启动成功”日志；README 所称重放后版本仍 4003000、行数仍 2 且内容不变的**事后查询输出未单独留存**，属证据缺口。
- **DB 约束**：database-constraints.txt 8 条 PASS（含 23514/22001），与 README 描述一致，但无原始 SQL 与连接信息。
- **测试**：module-tests.txt 记录 56 run / 0 失败（目标 6 类小计 34，与本次复跑一致）；red.txt 为 4.4.2-SNAPSHOT，MulticaseController 6 run / 5 failures，与 README 有效红灯说明一致。registered-java-suite.txt 只有套件名与 “all suites passed”，无命令、退出码和计数，不能从该文件核验具体通过数。
- 未发现密钥/凭据内容；未读取 `/private/tmp` 或账号文件。

## 边界与未验证

- 真实 HTTP、真实 PostgreSQL、4.4.3 迁移/空库/重放、pandapower 参考服务及 183 项检查：**仅父证据审阅**，本次未重跑、未连接真实服务。
- 未验证：官方同学 1 三节点 S1（尚未合入）、正式数值独立验收、全量 56 项回归、部署/性能/高可用/前端、`dsh/README.md`。
