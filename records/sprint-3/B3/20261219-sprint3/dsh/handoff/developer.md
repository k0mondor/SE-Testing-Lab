# developer 交接

1 真实阻断缺陷：未发现。
2 非阻断风险：普通未知caseId返回404，与草案要求返回400冲突，待裁定（SimulationController.java:246-251）；服务层和DB不校验历史JSON内容（SimulationHistoryService.java:36-56）；下游错误体超过4096字符被判502（SimulationController.java:418-428）；保存路径不拒绝NULL_UUID，而查询路径拒绝。
3 缺失测试/未验证：迁移仅做文本断言，Jdbc DAO无自动化测试；HISTORY_RESULT_INVALID、旧/新记录混排、三节点超时与512B边界未测；未运行测试、Maven、DB或HTTP。
