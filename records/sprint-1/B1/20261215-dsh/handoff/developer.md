# developer 交接（只读审查）

任务 ID：B1-DSH-20261215。

## 审计结论

未发现阻断性缺陷或已确认的越权、漏校验问题。

- 分配：`UserController.java:222-227` 只允许本租户的 TENANT_ADMIN 分配该角色；`UserDataValidator.java:96-100` 要求该工程师属于请求租户且不绑定客户；`UserServiceImpl.java:225-226` 按调用方租户校验；`AuthController.java:76,87` 允许该工程师读取自身信息并注销；`authority.ts:9`、`auth.ts:73` 与后端角色保持一致。
- 运行：`SimulationController.java:39` 只允许持有有效租户的 SIMULATION_ENGINEER 访问；`:41-47,57-61,77-89` 拒绝伪造字段、数组、标量等非对象输入，并检查下游返回的字段与类型；`:63-74` 将超时、未收敛、服务异常和中断分别映射为约定错误；`SimulationClient.java:44-46` 区分 422 与其他失败。未发现将身份或请求中的字段传递给下游的路径。

## 非阻断问题/风险与未验证范围

- `UserController.java:222-227` 的前置校验只以引擎角色构成拦截条件；更新既有工程师时，其角色不可变更这一点由校验器的既有逻辑保证，模块测试未覆盖这条更新路径。
- 模块测试未覆盖：TENANT_ADMIN 创建工程师的成功路径、`UserServiceImpl` 的实际调用链路、HTTP 层的 401/403 响应体结构；这些点依赖 `records/sprint-1/B1/20261214-completion/` 记录，未独立复验。
- 运行接口没有单独的响应字节上限（入站请求全局限制为 16 MiB），遇到超大请求时可能产生内存风险；重复的 JSON 键未被拒绝。
- webconsole 仅放行工程师会话；工程师登录后 `/api/system/params` 仍为 403（前端已忽略该错误），路由与菜单未接入，属于页面集成的后续工作。
- 真实环境的登录、跨租户和历史隔离未验证。

## 声明

未修改任何文件，未运行测试。
