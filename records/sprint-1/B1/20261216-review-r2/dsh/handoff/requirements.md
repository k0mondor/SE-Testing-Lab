**A. 总超时覆盖完整交换**：[SimulationClient.java:43-50](app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java#L43-L50) 以总超时等待完整响应并取消后续异步读取；[SimulationController.java:125-126](app/deliverable/core/src/application/src/main/java/com/sconnect/server/controller/SimulationController.java#L125-L126) 将 `HttpTimeoutException` 映射为 504。测试 [SimulationClientTest.java:86-112](app/deliverable/core/src/application/src/test/java/com/sconnect/server/service/simulation/SimulationClientTest.java#L86-L112)、[SimulationControllerTest.java:323-331](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java#L323-L331)；[red-r2.txt:51-82](records/sprint-1/B1/20261216-review-r2/red-r2.txt) 修复前等待 512ms/未抛异常，[focused-green-r2.txt:36,39,44](records/sprint-1/B1/20261216-review-r2/focused-green-r2.txt) 通过（109/104ms）。

**B. 空白 caseId**：Controller:111-116 `isBlank()`→400，其他非空串仍严格匹配→404；测试 [SimulationControllerTest.java:183-203](app/deliverable/core/src/application/src/test/java/com/sconnect/server/controller/SimulationControllerTest.java#L183-L203)；red:37-46（原返回 404），green 12/12。

application 18/18。契约对应 [backend-sprint1.md:44](docs/backend-sprint1.md#L44)、[92](docs/backend-sprint1.md#L92)、[120](docs/backend-sprint1.md#L120)。

缺项：无连接总超时专项测试；未做端到端；证据来自临时脚手架。
