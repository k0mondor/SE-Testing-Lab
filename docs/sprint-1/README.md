# 软件测试课程 · 第一阶段交付目录

**4.4.2 已按单机 Docker、已初始化数据卷和 Linux 控制台快照签收。** [发布提交 003c20a](https://github.com/k0mondor/SE-Testing-Lab/commit/003c20a57a75eaad46b93843f12f69f60dcf5e17) · [阶段报告](../sprint1-report.md) · [课程交付追踪](../deliverables.md)

快速评阅可先看 01、03、04。复核单项结论时，从 02 的需求编号进入日志，按 05 复现，最后用 06 核对版本和证据。

- [01-阶段总结](01-阶段总结.md)
- [02-需求与测试追踪矩阵](02-需求与测试追踪矩阵.md)
- [03-测试与缺陷度量](03-测试与缺陷度量.md)
- [04-测试工程师Agent过程改进](04-测试工程师Agent过程改进.md)
- [05-联合验收方案与记录](05-联合验收方案与记录.md)
- [06-交付证据索引](06-交付证据索引.md)

|老师要求|本轮可查材料|后续交付|
|---|---|---|
|目标软件与架构|[版本源码](https://github.com/k0mondor/SE-Testing-Lab/tree/4.4.2)、[部署](../../deploy/README.md)、[架构](../architecture.md)|继续保留各版可运行环境和升级说明|
|运行记录、Scrum 与测试驱动|[分工](../team-plan/01-overall-plan.md)、[第一轮记录](../../records/sprint-1/)、[DSH 规范](../dsh-practice.md)|各轮关联需求、失败、修复和复测记录，标明缺口|
|原版、新功能和最终回归|[BASE](../../tests/baseline/cases.md)、[SIM](../../tests/e2e/cases.md)、[FINAL](../../tests/final/manifest.json)|逐版补用例、执行状态和覆盖缺口|
|高可用性、性能与安全|[非功能计划](../../tests/nonfunctional-plan.md)、本次停服恢复与权限验证|分别记录单容器恢复和副本切换，补充负载、阈值与实测结果|
|汇报 PPT|本轮分工、度量与缺陷案例见分册|最终统一制作，包含各成员贡献与跨版本比较|
