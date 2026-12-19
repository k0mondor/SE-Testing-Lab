# Sprint 3 后端：多算例校验、负荷快照与历史升级

本文对应同学 2 的 B3 / Issue [#42](https://github.com/k0mondor/SE-Testing-Lab/issues/42)，在已合并的 Sprint 2 基线上实现 [Sprint 3 多算例提案](sprint-3-simulation.md) 的后端部分。官方同学 1 三节点求解实现尚未合入；控制器和数据库先用与提案一致的契约及真实 pandapower 临时参考服务验证，正式 S1 到位后仍需按最终返回联调。

## 双模型请求

仍使用原有路由、鉴权、4096 UTF-8 字节上限、2s 连接/5s总超时和错误体，只有当前租户 `SIMULATION_ENGINEER` 可调用。

| 算例 | 接受字段 | 约束 |
|---|---|---|
| `two-bus-20kv-v1` | `caseId`，可选 `loadFactor` | 与原第二轮完全相同；loadFactor 为有限 JSON 数字，默认1.0，闭区间[0.5,1.5]；出现 loads 或额外字段返回400 |
| `three-bus-20kv-v1` | 必填 `caseId`、`loads` | 不接受 loadFactor 或其他字段；混用、缺失、重复键均返回400 |

三节点 loads 必须是恰有两个对象的数组。每个对象只能含 busId、pMw、qMvar；busId 只能是 BUS-A、BUS-B 且各出现一次，顺序不限。pMw 为有限 JSON 数字且属于 [0,2] MW，qMvar 为有限 JSON 数字且属于 [0,0.6] Mvar。布尔、字符串、null、对象/数组、NaN/Infinity、溢出和越界值在入口返回400，不调用下游、不写历史。

```json
{"caseId":"three-bus-20kv-v1","loads":[
  {"busId":"BUS-A","pMw":1,"qMvar":0.3},
  {"busId":"BUS-B","pMw":1,"qMvar":0.3}
]}
```

core 只向下游转发规范 caseId 和对应字段：三节点只发送 caseId 与 loads，顺序与提交一致；双节点保持省略默认倍率时的旧内部请求。身份、令牌、租户、runId、endpoint 和任何伪造字段都不会转发。

> 契约待确认：组长提案写“未知模型…返回400”，G0 v2 及已合并回归要求普通未知 caseId 返回404 UNKNOWN_CASE。当前实现保留简单未知请求的404，同时把携带 loads 的未知模型或畸形多算例请求作为入口格式错误返回400。已在 Issue #42 标识，待组长确认后如调整只改入口映射，不影响历史与数据。

## 公开结果与下游校验

双节点响应字段保持不变：runId、caseId、loadFactor、converged、buses、lines。三节点响应为 runId、caseId、loads、converged、buses、lines，省略不适用的 loadFactor；loads 是规范化数值快照，保持提交顺序。

```json
{
  "runId":"cff67bb3-9db6-4201-9f3e-d4f601eba997",
  "caseId":"three-bus-20kv-v1",
  "loads":[{"busId":"BUS-A","pMw":1.0,"qMvar":0.3},{"busId":"BUS-B","pMw":1.0,"qMvar":0.3}],
  "converged":true,
  "buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-A","voltagePu":0.998394606302},{"id":"BUS-B","voltagePu":0.997592311923}],
  "lines":[{"id":"LINE-1","loadingPercent":60.39833371},{"id":"LINE-2","loadingPercent":30.21130827}]
}
```

三节点下游 200 仍必须严格只含 caseId、converged、buses、lines；caseId 必须匹配请求。buses 恰为 BUS-SLACK、BUS-A、BUS-B，lines 恰为 LINE-1、LINE-2，每个 ID 唯一且数值有限。缺失、重复、未知 ID、非有限值、额外诊断、converged=false 或错误模型均映射为502 SIMULATION_BAD_RESPONSE，不返回部分成功数据。既有下游状态、业务错误码、503/504 和脱敏规则保持 G0 v2。

## 历史快照与查询

三节点请求一旦通过入口校验即视为受理：在其后真实求解成功、受控失败、服务停止或超时，都会保存提交时的 loads 规范化快照和安全结果/错误码。拒绝请求不写历史。双节点继续保存生效 loadFactor；三节点 loadFactor为空、loads_json非空，两种输入在服务层与数据库层互斥。

列表仍为 `GET /api/simulation/history?page=0&pageSize=20`，详情 `GET /api/simulation/history/{runId}`，按 createdAt DESC、runId DESC 稳定分页，UTC 毫秒输出 ISO-8601 Z。仅本人可读，跨用户、跨租户与不存在详情统一404。

- 旧/双节点列表项：runId、caseId、loadFactor、createdAt、status，失败项附 errorCode；详情成功附 result，失败无 result。仍省略不适用的 loads。
- 三节点列表项：runId、caseId、loads、createdAt、status，失败项附 errorCode；不返回 loadFactor 或 result。
- 三节点成功详情：同一摘要加 result，result 与当次公开响应等价；失败详情保留 loads 和 errorCode，无 result。
- 快照来自写入时请求并被持久化，查询不读取当前页面或当前表单。数值按 IEEE 双精度规范序列化，因此 JSON 的 1 与 1.0 都表示同一数值；顺序保留提交顺序。结果 JSON 仍限制8192 UTF-8字节，loads快照数据库列512字符且服务检查512 UTF-8字节。

## 数据模型与正式迁移

已合并的4.4.2表保留在原迁移4.4.2.0中不改。新代码与依赖版本升至4.4.3-SNAPSHOT，包内规范化版本4.4.3.0；仓库core、connectivity、edgeruntime共81个POM同步，未增加外部依赖。

新迁移 `V4_4_3_0Migration` / `upgrade/lts/4.4.3.0/schema_update.sql`：

1. 添加可空 loads_json VARCHAR(512)。
2. 将 load_factor 改为可空，保留已有旧值。
3. 移除无条件 load_factor 范围约束，添加 simulation_history_case_input_check：双节点必须load_factor非空且在[0.5,1.5]且loads_json空；三节点必须load_factor空、loads_json非空且 octet_length<=512。
4. 保留结果/错误形态约束、主键、UTC列及两个归属索引。

空库 schema-entities.sql 直接声明最终形状。升级由既有 SystemPatchApplier 在启动时选择(4.4.2.0,4.4.3.0]，成功后记录4.4.3.0，无需清库或手工SQL；强制重放已验证幂等。原始4.4.1.0/4.4.2.0迁移槽未改写。

## 验证与限制

- 后端模块测试覆盖双节点兼容、三节点默认/边界/乱序、类型/范围/混用/重复键/额外字段、无效下游形状、成功与失败快照、旧记录和分页隔离。对应记录见 [Sprint 3 验收记录](../records/sprint-3/B3/20261219-sprint3/README.md)。
- 真实 PostgreSQL16.16验证：空库安装得到最终约束与索引；由已合并main的4.4.2安装器创建的真实旧库自动升到4.4.3.0，两条旧记录(成功/失败)归属、输入、结果字节和状态完整保留；强制重放后仍完整。
- 官方同学1三节点服务未合入，真实HTTP的当前下游是本人使用仓库锁定pandapower3.5.6运行的临时参考服务，只用于验证core接口、持久化与网络路径。它不属于同学1交付物，不能记为S1完成或同学4独立数值验收；官方服务到位后需复核内部响应字段、边界和故障映射。
- 正式Docker/Windows部署、页面拓扑与人工演示、性能/高可用/安全测试由同学3/4/5及组长继续。后端不实现自由绘图、电磁暂态或通用电路编辑。
