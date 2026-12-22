# 4.4.3 第二阶段签收记录

2026-12-22，项目组长确认限定范围签收。发布对象为课程项目第二阶段的双节点电网仿真，适用于已验证的单机 Docker 测试环境。保留两项失败及未执行项。本次签收不代表全系统、生产安全或高可用验收通过。

## 版本范围

- [4.4.3 发布页](https://github.com/k0mondor/SE-Testing-Lab/releases/tag/4.4.3)对应独立 Git 标签。业务源码和部署配置来自 [be66b19](https://github.com/k0mondor/SE-Testing-Lab/tree/be66b19f706ff1c7062368740d01466f47a840d8)，测试脚本和阶段记录取自 [7dce44d](https://github.com/k0mondor/SE-Testing-Lab/tree/7dce44de1061cb990e75c0efe40d3f39ef6c8a79)。后者含第三阶段功能，不能用作本次运行版本。
- 组长实测复用 537762a 隔离环境，其 app 目录与 be66b19 一致。升级、部署和非功能数据分别引用 E2 原记录。课程标签 4.4.3 与构建产物 4.4.2-SNAPSHOT、迁移版本 4.4.2.0 分开登记。
- 按[部署指南](../deploy/README.md)准备 Docker、JDK 25 和 Node 22 工具链。保留前端依赖锁文件适配及初始化图片修复，原版对照仅在构建副本中修补损坏图片。未引入第三阶段三节点求解和 P/Q 表单。

## 已签收范围

|范围|结论与证据|
|---|---|
|R09 / T09|默认及 0.5～1.5 倍率、越界和类型拒绝、重复与并发、按 ID 独立数值核对。组长 Y 线 16 组接口通过。|
|R10 / T10|本人历史、分页、同租户其他用户和跨租户隔离、停服提示、清空旧结果与恢复重试。最新扫描 14 页 1370 条记录，原 1355 条快照单独保留。|
|前轮回归|原版和候选均通过登录链路及规则链计算与过滤。设备上报和可见性各保留一项失败，见[双版本对照](../records/sprint-2/leader/20261222-review/baseline/README.md)。|
|过程改进|三线四角色会话和 12 条首次判断已归档。9/12 与预先裁定一致，故障检出 3/5。合成判断不计入系统测试通过数。|

## 例外及复测责任

1. 两版 X-R-04 异常输入错误分类和 X-R-06 撤销分配后数据可见性未通过。后端与测试成员优先核对客户授权边界，修复后按相同角色和输入复测，保留失败记录。
2. 4 号 INT 真实用例 25 条阻塞、1 条未执行。后续依照用例 ID 补测，组长记录与本人结果分开。5 号 HA-01 仍缺多副本部署，恢复数据仅证明单容器重启表现。
3. 遗留项由 [#54](https://github.com/k0mondor/SE-Testing-Lab/issues/54) 和 [#23](https://github.com/k0mondor/SE-Testing-Lab/issues/23) 跟踪。第三阶段 T11、T12 和 FINAL 全量回归另行验收。

[阶段索引](../records/sprint-2/README.md) · [执行报告](../records/sprint-2/leader/20261222-review/README.md) · [测试工程师度量](../records/sprint-2/leader/20261222-review/tester.md) · [独立测试](../records/sprint-2/T2/report.md) · [接口契约](simulation-contract-v2.md)
