# 性能测试（PERF-01 / PERF-02）

本目录按[测试规范](../../docs/testing.md)与[非功能测试方案](../nonfunctional-plan.md)提供可复跑的压测脚本 `run_perf.py`。

## 运行方式

仅在隔离的本地测试环境运行。测试账号通过环境变量传入，禁止写入仓库：

```powershell
$env:SC_SIM_USER = "<simulation-engineer-email>"
$env:SC_SIM_PASS = "<password>"
python -B tests/performance/run_perf.py --base-url http://127.0.0.1:28280 --load-factor 1.25 --warmup-sec 10 --stage-sec 20 --levels 1,2,4,8 --page-size 20
```

## 覆盖与判定

- **PERF-01 (`POST /api/simulation/run`)**：固定 `two-bus-20kv-v1` 与 `loadFactor`，逐级递增并发。业务成功同时校验 HTTP 200、有效 UUID `runId`、`converged=true` 及节点电压/线路负载率在 [G0 v2](../../docs/simulation-contract-v2.md) 容差内（`1e-8` p.u.、`1e-5` 个百分点）。
- **PERF-02 (`GET /api/simulation/history`)**：在固定历史条数下按 `page=0&pageSize=20` 递增并发查询，核对测试前后 `totalElements` 一致。
- 每阶段结束自动采样 `deploy-core-1`、`deploy-simulation-1`、`sconnect-postgres-1`、`sconnect-redis-1` 的 CPU 与内存用量。
