# Sprint 2 仿真接口契约 · G0 v2

2026-12-18 · 4.4.3 组内联调基线 · R09/T09、R10/T10

以 [4.4.2 RC](https://github.com/k0mondor/SE-Testing-Lab/commit/c049f1f) 为回归基线，对照 [#18 的求解服务](https://github.com/k0mondor/SE-Testing-Lab/pull/18)（2ead691）和 [#27 的 Core](https://github.com/k0mondor/SE-Testing-Lab/pull/27)（c4a2b3e，增量核对至 8f13a3b）。本文定义第二阶段的目标行为，分支提交与整版验收分别记录。第一轮仍按 [G0 v1](architecture.md) 拒绝倍率字段，不追溯生成历史。

## 1. 接口和身份

|调用者|方法与路径|成功返回|
|---|---|---|
|控制台 → Core|POST /api/simulation/run|200，本次完整结果|
|控制台 → Core|GET /api/simulation/history?page=0&pageSize=20|200，本人的摘要页|
|控制台 → Core|GET /api/simulation/history/{runId}|200，本人的单条详情|
|Core → 内网|POST http://simulation:8080/simulate|200，求解结果|

三个公开接口均通过现有认证客户端调用。匿名或登录失效 401，系统管理员、租户管理员、普通用户 403。仅当前租户的 SIMULATION_ENGINEER 可运行及读取本人历史。建号权限沿用 R01。列表、计数、详情都必须同时限制 tenantId 和 userId，值仅取自登录上下文。前端隐藏菜单不能代替服务端检查。

## 2. 运行与倍率

Content-Type 为 application/json，正文最多 4096 个 UTF-8 字节。只接受单个对象，拒绝重复键、尾随内容和额外字段，包括 userId、tenantId、runId、endpoint。以下两个请求均合法。

```json
{"caseId":"two-bus-20kv-v1"}
```

```json
{"caseId":"two-bus-20kv-v1","loadFactor":1.25}
```

- caseId 必填，非字符串、空或全空白返回 400。其他非空字符串按原值精确匹配，不自动去空格，未知值返回 404。
- loadFactor 省略时为 1.0。显式值为有限 JSON 数字，闭区间 [0.5, 1.5]。拒绝 null、字符串、布尔、非有限和越界值。未约定步长或小数位限制，前端不截断、不静默夹到边界。用户清空输入时应明确提示或显式恢复默认值。
- 求解端按 P = 1.0 × loadFactor MW、Q = 0.3 × loadFactor Mvar 同步缩放。拓扑、基准电压和线路参数不变。每次独立建模，禁止直接将上次输出乘倍率。
- Core 仅转发 caseId 和显式提供的 loadFactor。省略时保持第一轮内部请求。内部成功体严格只有 caseId、converged、buses、lines。Core 校验后补入本次 UUID runId 和生效 loadFactor。不要在内部成功体增加这两个字段。

### 公开成功响应示例

以下为契约示例，编号及时间仅用于说明关联关系。示例数值按独立参考计算。

```json
{
  "runId":"875273ae-d5c2-45b2-8d09-a69fab2749c6",
  "caseId":"two-bus-20kv-v1",
  "loadFactor":1.25,
  "converged":true,
  "buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-LOAD","voltagePu":0.9989984318420351}],
  "lines":[{"id":"LINE-1","loadingPercent":37.71098120136258}]
}
```

对象按 ID 匹配，数量固定，不得缺失、重复或出现非有限值。电压展示 6 位小数，线路负载率展示 4 位，loadingPercent 已经是百分数。计算偏差用原值，历史保留原精度。

## 3. 受理、错误与落库

通过鉴权及全部入口校验后才受理。调用下游前生成 runId 和 UTC 受理时间。每次受理独立编号，无幂等去重。单次下游连接上限 2 秒，总时限 5 秒覆盖完整正文，页面等待上限 10 秒，均不自动重试。页面等待超时不能推断服务端已取消或未写入。先刷新历史，再由用户决定是否重试。

|情形|HTTP 与标识|历史|
|---|---|---|
|未登录、无权限|401、403，平台认证错误|不写|
|入口格式或倍率错误、未知算例|400 INVALID_INPUT、404 UNKNOWN_CASE|不写|
|入口超限、媒体错误|413 PAYLOAD_TOO_LARGE、415 UNSUPPORTED_MEDIA_TYPE|不写|
|成功|200|SUCCESS，写完整公开结果|
|受理后下游返回匹配的受控错误|400 INVALID_INPUT、404 UNKNOWN_CASE、413 PAYLOAD_TOO_LARGE、415 UNSUPPORTED_MEDIA_TYPE、422 NOT_CONVERGED|写失败状态|
|下游 500、无效成功体、未知状态或不匹配的错误码|502 SIMULATION_BAD_RESPONSE|写失败状态|
|连接被拒、服务明确不可用或下游 503|503 SIMULATION_UNAVAILABLE|写失败状态|
|连接或完整请求超时|504 SIMULATION_TIMEOUT|写失败状态|
|持久化失败|500 GENERAL，平台安全消息|不返回成功，不再次求解，不承诺补写，按数据库实况核查|

业务错误示例

```json
{"error":{"code":"NOT_CONVERGED","message":"仿真未收敛"}}
```

失败状态与 errorCode 相同，不含结果、下游原文、SQL、地址、令牌或堆栈。成功结果 JSON 上限 8192 个 UTF-8 字节。受理后同步保存再响应。禁止仅凭 HTTP 状态判断是否落库。真实停容器可能引发连接超时，按 [#30](https://github.com/k0mondor/SE-Testing-Lab/issues/30) 保留观测与判据差异，另测明确拒绝及慢正文。

## 4. 历史列表与详情

page 默认 0、从 0 开始，pageSize 默认 20、范围 1–100，均为整数。负页码或非法页长为 400 INVALID_INPUT。无法绑定为整数的请求按 400 处理，页面兼容平台错误体，联调需验证。按 createdAt 降序、runId 降序排列。时间存 UTC 毫秒，接口为 ISO 8601 UTC 字符串，页面标明显示时区。稳定翻页测试使用固定数据集，期间新增记录时从首页刷新。

```json
{
  "data":[
    {"runId":"37e29265-b32d-4039-9004-a95953190398","caseId":"two-bus-20kv-v1","loadFactor":1.2,"createdAt":"2026-12-18T08:01:11.226Z","status":"SIMULATION_UNAVAILABLE","errorCode":"SIMULATION_UNAVAILABLE"},
    {"runId":"875273ae-d5c2-45b2-8d09-a69fab2749c6","caseId":"two-bus-20kv-v1","loadFactor":1.25,"createdAt":"2026-12-18T08:00:00Z","status":"SUCCESS"}
  ],
  "totalElements":2,"totalPages":1,"hasNext":false
}
```

- 列表不含 result。无记录时 data 为空数组、两项计数为 0、hasNext 为 false。超末页同样为空，保留真实总数和页数。查询不触发求解，不新增记录。
- 成功详情为成功摘要加 result 对象，内容与第 2 节当次响应等价，外层和内层 runId 一致，省略 errorCode。失败详情与失败摘要相同，省略 result。两种响应均不返回归属字段。
- 详情路径使用标准 8-4-4-4-12 十六进制 UUID，大小写均可。格式错误 400 INVALID_INPUT。不存在、同租户他人、其他租户均为 404 HISTORY_NOT_FOUND，统一提示“历史记录不存在”。存储结果无法解析为 500 HISTORY_RESULT_INVALID。
- 页面提交立即清旧表并禁重复提交。失败后恢复按钮，不展示上次结果。账号切换时清空查询缓存、详情和运行结果，取消或忽略迟到响应。详情显示当次倍率，禁止用当前输入替代。当前不提供删除、搜索、导出或管理员代查。

## 5. 联验与合并条件

|入口|执行与通过条件|负责人|
|---|---|---|
|T09 / Y|省略、1.0 计算等价，0.5、1.25、1.5 对照下表。低高低及并发调用逐次校验，拒绝非法值|1 提供基准，4 独立复核|
|T09 / INT|验证 4096/4097 字节、重复键、null、布尔、0.49999、1.50001。入口拒绝下游调用和历史增量均为 0。受理后注入 422、502、503、504，各保存一条失败记录|2、4|
|T10 / INT|A、B 同租户，C 异租户。A 的成功与失败详情仅 A 可读。B、C 取同一 ID 与不存在 ID 响应等价。比较三人列表总数。验证空页、越界页、同毫秒排序、重启持久化|2、4、5|
|页面 / INT|正常运行、倍率提示、双击、超时恢复、历史空态、翻页、详情和账号切换。浏览器与直接 API 分开留证|3、4|
|升级 / X|空库安装与首轮旧库保卷升级分别验证，复核原角色、原数据及固定算例；求解服务停止时仍可读取已有历史|5、2、4|

|倍率|BUS-LOAD（p.u.）|LINE-1（%）|
|---|---:|---:|
|0.5|0.9995997494508316|15.075318337797864|
|1.0|0.9991989968543008|30.16272930776694|
|1.25|0.9989984318420351|37.71098120136258|
|1.5|0.9987977407815526|45.262270281756926|

BUS-SLACK 恒为 1.0。按 #18 reference.py 的两节点高电压根公式复算，电压绝对容差 1e-8 p.u.，线路负载率绝对容差 1e-5 个百分点。数值表为预期，不能替代实际执行记录。

先同步 #18 与 main，再用 #27 和前端统一候选复核。截至 #27 的 8f13a3b，生成的 paths.ts 仅登记了仿真运行接口，两个历史路由仍待补齐。同学2提供 OpenAPI，同学3更新生成客户端，合入前在 app 目录执行 python -B -m unittest discover -s script/test -p test_api_contract.py -v，确认两个路由有声明，不放宽断言。4.4.3 是课程版本，#27 中 4.4.2-SNAPSHOT 和 4.4.2.0 分别是 Maven 版本和迁移编号。保留原版本映射与升级日志。

各成员在原任务归档 SHA、数据初态、独立预期、实际响应与复测，严禁提交凭据。测试工程师按[改进方案](dsh-practice.md)单列漏判、误报和阻塞。组长核对统一版本后签核。
