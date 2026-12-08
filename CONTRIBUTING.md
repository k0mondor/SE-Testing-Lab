# 协作说明

main保持可发布。先建Issue，再从最新main创建feat/<issue>-<topic>、fix/<issue>-<topic>、test/<issue>-<topic>或docs/<issue>-<topic>。小步提交PR，由其他成员审查后合并，不直接推main或强推共享分支。

meterials保留老师原始材料；开发在app进行。沿用app/CONTRIBUTING.md中的工程约定。公共接口修改由上下游确认，根部署配置和公共依赖锁文件统一协调。

每个任务需有负责人、验收条件和证据。模块作者负责模块测试和说明；系统测试负责人负责独立系统验证。使用Agent的代码同样需要人工检查。

PR说明实际执行的命令和结果；未运行标明原因，不用Agent自述代替执行证据。TDD记录先失败的测试、实现后通过和回归结果。提交前检查密钥、个人配置、构建产物与大文件。

main保护和必需CI检查需在GitHub另行配置；本地模板不会自动开启保护。阶段发布标签与对应提交、环境和结果记录在records。
