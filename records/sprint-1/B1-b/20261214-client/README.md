# B1-b 内部 HTTP 客户端阶段验证

关联 #8。基线 6571b22，工作目录为仓库根，macOS Temurin 25.0.2。客户端从构造参数取得固定端点、连接与请求超时，发送 JSON POST。上层仍须按 G0 解析结果、判定收敛并对外映射错误。此次只验证传输层。

```sh
javac -d /private/tmp/se8client app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java records/sprint-1/B1-b/20261214-client/SimulationClientCheck.java
java -cp /private/tmp/se8client SimulationClientCheck
```

编译退出 0。首次执行因沙箱禁止绑定回环端口退出 1（java.net.SocketException: Operation not permitted）。允许回环监听后执行退出 0，标准输出如下。

```text
PASS HTTP 200 response
PASS HTTP 503 sanitized failure
PASS request timeout
```

未执行真实 S1 调用、账号登录、全模块回归或页面联调。本次无功能红灯记录和 DSH 主子会话导出。

## 供组长确认的角色方案

建议租户管理员为本租户创建专用仿真工程师账号；仅仿真工程师可运行，所属租户及用户取自登录上下文。请确认管理员是否也能运行，以及账号是否关联客户。UserController.saveUser 已从当前用户派生租户；UserDataValidator 限制已有账号变更 authority，应优先走新账号创建链。JwtTokenFactory 写入权限并恢复租户，DefaultAccessControlService 单独维护角色权限映射。待 G0 确认后接入账号创建、令牌、运行接口及真实角色回归。
