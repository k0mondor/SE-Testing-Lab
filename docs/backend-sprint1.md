# Sprint 1 后端接口与账号说明

本文记录同学 2 按 **G0 v1（2026-12-15）** 实现的固定算例运行接口、角色权限和内部仿真调用。G0 来源为组长分支 `docs/g0-simulation-v1` 的 `requirements.md` 与 `architecture.md`；本分支的下列约定与 G0 一致。

## 角色与租户边界

| 操作 | SYS_ADMIN | 本租户 TENANT_ADMIN | CUSTOMER_USER | SIMULATION_ENGINEER | 未登录 |
|---|---:|---:|---:|---:|---:|
| 创建仿真工程师 | 否 | 仅本租户 | 否 | 否 | 否 |
| 运行固定算例 | 否 | 否 | 否 | 是 | 否 |
| 查询历史 | 否 | 否 | 否 | Sprint 2 仅本租户本人 | 否 |
| 读取自己的 `/api/auth/user`、注销 | 不适用 | 是 | 是 | 是 | 否 |

只有本租户管理员能创建独立 `SIMULATION_ENGINEER` 账号。工程师绑定有效租户、不绑定客户。用户、租户和角色从已验签令牌恢复，运行请求中的 `userId`、`tenantId` 等伪造字段一律拒绝。不同租户的工程师可以各自运行同一公共算例，结果归各自登录身份。新增角色不改变既有角色编号、管理员登录和禁止直接更改已有账号角色的规则；数据库 `authority` 为原字符串列，不需要建表或清库迁移。

## 准备工程师账号

1. 租户管理员调用 `POST /api/auth/login` 取得访问令牌。
2. 调用 `POST /api/user?sendActivationMail=false`。不要提交 `id`、`tenantId` 或客户编号；租户由服务端从登录身份取得。

   ```json
   {
     "email": "simulation-engineer@example.invalid",
     "authority": "SIMULATION_ENGINEER"
   }
   ```

3. 使用返回的用户 ID 调用 `GET /api/user/{userId}/activationLink`。响应含有一次性激活令牌，只通过受控渠道交给账号使用者，不写入公开记录。
4. 调用 `POST /api/noauth/activate?sendActivationMail=false`，提交激活令牌和符合当前密码策略的新密码。
5. 调用 `POST /api/auth/login`，确认 `/api/auth/user` 返回的 `authority` 为 `SIMULATION_ENGINEER` 后使用令牌运行算例。

隔离实例验收实际完成了租户管理员创建、激活链接、密码激活、真实密码登录和令牌调用。测试密码只在权限为 `0600` 的临时文件中使用，验收结束后删除。

## 页面到 core

`POST /api/simulation/run`，`Content-Type: application/json`，使用 `X-Authorization: Bearer <access-token>`。core 在入口先检查认证与角色，再从认证上下文取得身份。等待上限由页面设为 10 秒，core 内部调用另有 5 秒上限。

正文上限为 **4096 字节**。只接受以下对象，字段区分大小写，不裁剪标识，不允许额外参数、重复字段或尾随内容；第一轮拒绝 `loadFactor`：

```json
{"caseId":"two-bus-20kv-v1"}
```

空请求体、`null`、`{}`、数组、标量、错类型、空字符串或纯空白字符串、额外字段、重复键、无效 JSON 和非 JSON 媒体类型均被拒绝，不会调用计算服务。合法非空字符串若不是唯一支持的算例，返回 `404 UNKNOWN_CASE`；标识不裁剪，前导/尾随空格不会变成合法算例。

每次受理生成独立 UUID `runId`，随成功响应返回并写入 core 日志，供日志关联；第一轮不提供按 `runId` 查询。成功响应示例：

```json
{
  "runId": "875273ae-d5c2-45b2-8d09-a69fab2749c6",
  "caseId": "two-bus-20kv-v1",
  "converged": true,
  "buses": [
    {"id": "BUS-SLACK", "voltagePu": 1.0},
    {"id": "BUS-LOAD", "voltagePu": 0.9991989968543008}
  ],
  "lines": [
    {"id": "LINE-1", "loadingPercent": 30.16272930776498}
  ]
}
```

节点电压单位为标幺值 p.u.，线路负载率单位为百分比 %。core 校验 HTTP 200 响应：

- 顶层字段只能是 `caseId`、`converged`、`buses`、`lines`；内部服务不得返回 `runId` 或诊断字段。
- `caseId` 必须等于请求的 `two-bus-20kv-v1`，`converged` 必须是布尔真。
- `buses` 恰有两个唯一对象 `BUS-SLACK`、`BUS-LOAD`，`lines` 恰有一个对象 `LINE-1`；数组顺序不限。
- 节点对象仅含 `id`、`voltagePu`，线路对象仅含 `id`、`loadingPercent`；数值必须有限且不能是布尔值。
- 空响应、非法 JSON、缺失/多余字段、重复或未知 ID、错误数值和 200 携带 `converged=false` 都视为协议失败，返回 `502 SIMULATION_BAD_RESPONSE`，不返回部分结果。

数值验收以同学 1 的 `reference.py` 独立解析结果为基准，绝对容差为电压 `1e-8 p.u.`、负载率 `1e-5` 个百分点，比较原始数值而非显示舍入值。

## 对外错误

仿真业务错误体统一为：

```json
{"error":{"code":"NOT_CONVERGED","message":"仿真未收敛"}}
```

| 触发条件 | core HTTP | `error.code` | 安全消息 |
|---|---:|---|---|
| 请求格式、类型、空 ID、重复键、额外字段 | 400 | `INVALID_INPUT` | 输入参数错误 |
| 未登录、令牌失效 | 401 | 平台认证错误体 | 沿用平台 |
| 角色无权限或租户无效 | 403 | 平台权限错误体 | 沿用平台 |
| 合法字符串但不是已知算例 | 404 | `UNKNOWN_CASE` | 算例不存在 |
| 正文超过 4096 字节 | 413 | `PAYLOAD_TOO_LARGE` | 请求体过大 |
| 非 JSON 媒体类型 | 415 | `UNSUPPORTED_MEDIA_TYPE` | 请求格式错误 |
| 求解未收敛（提交给下游的 422 `NOT_CONVERGED`） | 422 | `NOT_CONVERGED` | 仿真未收敛 |
| 下游 500、无效 200、未知状态或状态与受控码不匹配 | 502 | `SIMULATION_BAD_RESPONSE` | 仿真计算失败 |
| 连接失败、下游 503 或等待被中断 | 503 | `SIMULATION_UNAVAILABLE` | 仿真服务不可用 |
| 连接超时或请求总超时 | 504 | `SIMULATION_TIMEOUT` | 请求超时 |

下游响应只作为分类依据。错误消息一律由 core 按固定表生成，不返回下游原文、内部地址、凭证或异常栈。认证 401 和权限 403 沿用 SConnect 的平台错误体，其他仿真业务错误使用上面的 `error.code`/`error.message`。

## core 到仿真服务

core 只向配置中的固定端点发送规范正文 `{"caseId":"two-bus-20kv-v1"}`，不转发账号、令牌、租户、`runId` 或页面原文。内部客户端保留每个响应的 HTTP 状态与正文；适配层只接受 G0 允许的受控业务码，并对状态和码做配对检查：

| 下游状态 | 可接受的下游业务码 | core 处理 |
|---:|---|---|
| 200 | 成功响应结构 | 严格校验后补 `runId` |
| 400 | `INVALID_INPUT` | 400 `INVALID_INPUT` |
| 404 | `UNKNOWN_CASE` | 404 `UNKNOWN_CASE` |
| 413 | `PAYLOAD_TOO_LARGE` | 413 `PAYLOAD_TOO_LARGE` |
| 415 | `UNSUPPORTED_MEDIA_TYPE` | 415 `UNSUPPORTED_MEDIA_TYPE` |
| 422 | `NOT_CONVERGED` | 422 `NOT_CONVERGED` |
| 500 | `INTERNAL_ERROR` | 502 `SIMULATION_BAD_RESPONSE` |
| 503 | 不作为成功；正文不返回 | 503 `SIMULATION_UNAVAILABLE` |
| 其他 | 任意 | 502 `SIMULATION_BAD_RESPONSE` |

配置项：

| 配置键 | 环境变量 | G0 值 |
|---|---|---:|
| `simulation.endpoint` | `SIMULATION_ENDPOINT` | `http://simulation:8080/simulate` |
| `simulation.connect-timeout-ms` | `SIMULATION_CONNECT_TIMEOUT_MS` | `2000` 毫秒 |
| `simulation.request-timeout-ms` | `SIMULATION_REQUEST_TIMEOUT_MS` | `5000` 毫秒 |

请求同步执行一次，不自动重试。请求总超时按完整交换的墙上时间计算，覆盖连接、等待响应头及读取完整响应正文；到时后取消异步请求并返回 504，即使下游已发送响应头和部分正文也不能延长等待。客户端超时只结束 core 等待，不代表求解器一定已取消。部署时 core 与 S1 仅通过受限内部网络通信，页面只访问 core。自托管 core 时应显式传入 `--install.data_dir=<已修复的构建数据目录>`，否则在非常规路径下创建租户时可能无法加载默认规则链。

## 第一轮边界

- 只支持固定算例 `two-bus-20kv-v1`；`loadFactor`、结果对照、历史写入、分页和详情属于 Sprint 2。
- 每个受理请求生成 `runId` 并记录；失败请求不写历史。
- 端点校验覆盖 4097 字节至平台硬上限 16 MiB，返回 `413 PAYLOAD_TOO_LARGE`；超过平台 16 MiB 时，既有 `PayloadSizeFilter` 会在控制器之前返回平台 413 文本，正文不是仿真 `error` 结构。该平台级边界由部署/安全测试继续评估。
- 工程师最小权限用于自身身份、注销和固定算例运行。页面路由、菜单及 U1-b 对接由同学 3 完成。
- 公开记录不包含测试账号的邮箱、密码、令牌或 DSH 密钥。
