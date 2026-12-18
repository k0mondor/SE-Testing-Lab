# G0 架构与接口

2026-12-15 · v1 · 与 [需求与验收](requirements.md) 配套。本文定义联调目标，完成情况以测试记录为准。

## Sprint 1 同步调用

1. webconsole 使用现有认证机制向 core 提交 POST /api/simulation/run。页面只访问 core，等待上限 10 秒。core 先鉴权，再校验请求。每次受理生成独立 UUID runId，供日志关联。第一轮不承诺按 ID 查询。
2. core 读取 simulation.endpoint（容器默认 http://simulation:8080/simulate），连接上限 2 秒，单次请求总上限 5 秒，不自动重试。用户不能指定下游地址。内部 POST /simulate 只转发下述 JSON，不转发账号、令牌、租户或 runId。
3. productservices 中的 Python 服务仅访问预定义本地模型，使用 pandapower 同步计算，不访问 SConnect 数据库。Compose 服务名 simulation，仅接入 sconnect_net，不发布宿主端口。GET /health 返回 HTTP 200 和 {"status":"ok"}，另用实际算例确认计算能力。Waitress 两线程，OpenBLAS 一线程。记录容器 CPU、内存和 Kafka 状态，容量阈值待同学5实测确定。客户端超时不代表求解已取消。

### 正常示例

两段 POST 使用 Content-Type application/json，正文上限 4096 字节。仅接收以下对象，字段区分大小写，不裁剪标识，不接受额外参数。

```json
{"caseId":"two-bus-20kv-v1"}
```

core 返回 HTTP 200。内部服务的成功体与下例相比仅少 runId，由 core 校验结果后补入。

```json
{
  "runId": "875273ae-d5c2-45b2-8d09-a69fab2749c6",
  "caseId": "two-bus-20kv-v1",
  "converged": true,
  "buses": [
    {"id":"BUS-SLACK","voltagePu":1.0},
    {"id":"BUS-LOAD","voltagePu":0.9991989968543008}
  ],
  "lines": [{"id":"LINE-1","loadingPercent":30.16272930776498}]
}
```

core 校验 JSON、caseId 与请求相同、converged 为布尔真、对象集合恰好如上且 ID 唯一、数值有限且非布尔。数组顺序不限。voltagePu 为标幺值，loadingPercent 已是百分数。参考容差用于测试，页面只负责显示舍入。

### 错误与前端适配

仿真业务错误结构示例（HTTP 422）如下。core 只映射允许的状态与码，生成安全提示，禁止返回内部原文、堆栈和地址。认证失败沿用平台错误体，页面按 HTTP 状态处理。

```json
{"error":{"code":"NOT_CONVERGED","message":"仿真未收敛"}}
```

|触发条件|内部响应或来源|core 返回|页面行为|
|---|---|---|---|
|未登录或令牌失效|core 拒绝|401，平台认证错误|重新登录|
|角色不允许|core 拒绝|403，平台权限错误|提示无权限|
|请求格式、类型、空 ID 或字段错误|入口校验或 400 INVALID_INPUT|400 INVALID_INPUT|提示输入错误|
|如 {"caseId":"missing"}|入口校验或 404 UNKNOWN_CASE|404 UNKNOWN_CASE|提示算例不存在|
|正文超限|413 PAYLOAD_TOO_LARGE|413 PAYLOAD_TOO_LARGE|提示请求过大|
|非 JSON 媒体类型|415 UNSUPPORTED_MEDIA_TYPE|415 UNSUPPORTED_MEDIA_TYPE|提示格式错误|
|求解未收敛|422 NOT_CONVERGED|422 NOT_CONVERGED|显示未收敛，清空表格|
|计算内部异常、无效 200、未知状态或码不匹配|500 INTERNAL_ERROR 或协议异常|502 SIMULATION_BAD_RESPONSE|提示计算失败|
|连接被拒、服务不可用|连接失败或 503|503 SIMULATION_UNAVAILABLE|提示服务不可用|
|连接或请求超时|客户端超时|504 SIMULATION_TIMEOUT|提示超时|

同学2在内部客户端保留状态与受控错误类型，先区分超时再处理一般 I/O 错误。成功体验证可放 core 适配层。前端在 U1-b 将 422 映射为原型未收敛状态；403、504 映射为 forbidden、timeout，其他业务失败显示安全提示。所有失败清空旧结果并允许重试。正式账号、拒绝链路和真实网络分别留证。

## 第二轮设计边界

第二轮以 [G0 v2 仿真接口契约](simulation-contract-v2.md) 为联调与验收依据。第一轮仍拒绝 loadFactor 字段。

- 增加可选有限 JSON 数值 loadFactor，默认 1.0，闭区间 [0.5, 1.5]。同时缩放有功与无功，线路和电压基准不变。越界返回 400 INVALID_INPUT。
- core 保存记录，以 runId 为记录主键，记录 UTC 时间 createdAt、可信 tenantId/userId、算例、倍率、状态、结果或安全错误码。拒绝请求不写入仿真历史。
- GET /api/simulation/history?page=0&pageSize=20，从第 0 页起，pageSize 为 1–100。按 createdAt 降序、runId 降序稳定排序，返回 data、totalElements、totalPages、hasNext。GET /api/simulation/history/{runId} 获取详情。列表和详情都先按当前租户及用户过滤，不可见记录与不存在记录统一返回 404。

## 为什么采用课堂方案 B

集成的判断依据是用户从哪里进入、谁决定能否运行、谁处理计算结果，以及运维能否发现和恢复故障。只在菜单挂一个外部工具链接（方案 A）无法证明平台控制了这些行为。方案 B 将仿真纳入平台业务，允许求解器独立部署。独立容器是否满足课堂边界、稳态潮流与倍率是否覆盖课程所指的电路仿真，仍由组长向老师确认。

### 4.4.1 原平台职责

依据 [原平台架构](../app/doc/architecture.md) 简化。规则引擎属于 core，协议网关和边缘端有各自入口。

```mermaid
flowchart LR
  Web[webconsole] -->|REST / WS| Core[core 含规则引擎]
  Gateway[connectivity 协议网关] --> Kafka --> Core
  Edge[edgeruntime] <-->|gRPC| Core
  Core --> DB[(平台存储)]
  Core -->|REST| PS[productservices]
```

### 集成后的业务职责

```mermaid
flowchart LR
  U[工程师] --> W[控制台仿真菜单]
  W --> C[core 校验身份和输入]
  C -->|拒绝| E[页面显示错误]
  C -->|受理| S[productservices 仿真适配]
  S --> P[pandapower]
  P --> S
  S --> V[core 校验响应和转换错误]
  V --> W
```

第一轮固定算例不需要设备遥测触发。协议网关和规则引擎由 X 线做原功能回归。Y 线核对求解前后的数值，INT 线核对跨模块行为。仅凭健康检查成功不能证明三条线均通过。

### 单机 Compose 部署与核验

下图按 [核心配置](../deploy/compose.core.yml) 和 [仿真叠加配置](../deploy/compose.simulation.yml) 绘制，端口为仓库默认值。每次验收保存合并后的脱敏配置、运行容器和实际端口。

```mermaid
flowchart LR
  B[浏览器] -->|127.0.0.1:28100| W[控制台开发服务器]
  W -->|default 网络代理| C[core:28280]
  H[宿主机接口复测] -->|127.0.0.1:28280| C
  C -->|infra 网络| S[simulation:8080 内含 pandapower]
  C --> I[平台基础设施]
```

simulation 未配置宿主端口映射，不能由此推断同网其他容器无法访问。核对控制台网络请求、core 调用记录、实际端口及服务恢复，见[测试说明](testing.md)。内部请求不带 runId，按受控时间窗、输入和调用次数关联。
