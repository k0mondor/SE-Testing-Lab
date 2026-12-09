# SE-Testing-Lab

软件测试课程小组项目：使用多Agent团队、Scrum和TDD，在SConnect中集成电网仿真功能，并提交可复查的测试与改进证据。

## 仓库导航

|目录|用途|
|---|---|
|meterials/code、meterials/docs|课程提供的代码和作业要求，保持原样|
|app|实际开发的SConnect副本，保留原有五模块架构|
|agent-team|多Agent配置与运行入口，待选型验证|
|tests|新增系统级测试；模块测试留在app对应模块|
|deploy|整体部署入口与配置说明|
|docs|需求、架构、分工、开发和测试说明|
|records|Sprint计划、执行证据、度量与回顾|

## 当前状态

已配置DSH四角色开发团队，并在本机Docker中构建、初始化SConnect核心服务，前后端已接通。启动步骤见[Docker环境指南](deploy/README.md)，Agent配置见[四角色指南](agent-team/README.md)。全新机器复现及完整功能回归仍待验证；pandapower仿真功能尚未开发。

先阅读[协作说明](CONTRIBUTING.md)、[开发说明](docs/development.md)及[交付追踪](docs/deliverables.md)。不要把老师基线的既有问题记成新增功能造成的回归。
