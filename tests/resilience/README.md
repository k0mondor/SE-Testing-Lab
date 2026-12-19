# 故障恢复与高可用性测试（REC-01 / REC-02 / HA-01）

本目录按[测试规范](../../docs/testing.md)与[非功能测试方案](../nonfunctional-plan.md)提供可复跑的恢复与冗余核查脚本 `run_resilience.py`。

## 运行方式

脚本仅操作显式指定的测试容器（`deploy-simulation-1`、`deploy-core-1`），不清空任何数据卷，不重置数据库，不触碰其他项目容器：

```powershell
$env:SC_SIM_USER = "<simulation-engineer-email>"
$env:SC_SIM_PASS = "<password>"
python -B tests/resilience/run_resilience.py --base-url http://127.0.0.1:28280
```

## 覆盖与判定

- **REC-01（仿真服务停启恢复）**：记录基线运行与历史总数后停止 `deploy-simulation-1`，观测故障窗口错误码（`503`/`504`）与延迟，同时验证平台认证接口和已有历史详情仍返回 HTTP 200；启动同一容器后记录健康恢复、首个成功和连续三次成功时间，并确认数据未丢失。
- **REC-02（Core 容器保卷重启）**：重启 `deploy-core-1`，记录 `/api/noauth/setup/state` 恢复窗口，重登录后核对已有历史条数与单条详情不变，并验证重启后可正常执行新仿真。
- **HA-01（多副本切换核查）**：检查 `simulation` 实际运行副本数；单副本部署时明确登记为 `BLOCKED`，不以单容器重启冒充高可用证明。
