# E2 非功能验证与 4.4.2.0 升级复验报告

2026-12-19，5 号 VanadisssSSS，Sprint 2 [#23](https://github.com/k0mondor/SE-Testing-Lab/issues/23)。依据最新 `main`（[`2e1db8d`](https://github.com/k0mondor/SE-Testing-Lab/commit/2e1db8d)）、[部署任务书](../../../../docs/team-plan/06-deployment-evidence.md)、[非功能测试方案](../../../../tests/nonfunctional-plan.md)与 [G0 v2 契约](../../../../docs/simulation-contract-v2.md) 执行。

本轮在单机 Docker 全栈环境中完成：Sprint 1 (`4.4.1.0`) → Sprint 2 (`4.4.2.0`) 保卷升级验证与修复、`SEC-01`/`SEC-02 镜像依赖`/`SEC-03`、`PERF-01`/`PERF-02`、`REC-01`/`REC-02` 以及 `HA-01` 冗余评估。

## 1. 环境与版本

- **代码基线**：`main` `2e1db8d`（工作分支 `test/23-e2-nonfunctional`）
- **宿主机与 Docker**：Windows 11，Docker Engine `29.10.1`（Linux 容器模式，20 vCPU，约 7.62 GiB / 8,179,593,216 B 可用内存）
- **后端构建**：使用 `se-testing-lab/builder:jdk25-node22` 清空 `deploy_backend-source` 后全量同步构建 `sconnect-4.4.2-SNAPSHOT-boot.jar`（`BUILD SUCCESS`，01:51 min）；`repair-widget-images.mjs` 仅修补构建卷内 `dashboards.json`
- **仿真镜像**：`se-testing-lab/simulation:sprint2-2e1db8d`（`sha256:bd9aef045aca1cd1d4ffdfebc9fd5336e4bea61385bc427437b22ef0af755395`，基于 `python:3.13.2-slim-bookworm`，运行用户 `10001:10001`，Waitress 2 线程，`OPENBLAS_NUM_THREADS=1`）
- **测试账号与数据**：隔离创建专用测试租户与 `SIMULATION_ENGINEER` 账号（密码随机生成，运行后清理，不写入仓库或报告）；原有 `SYS_ADMIN` 账号及数据卷全程保留。

## 2. 4.4.1.0 → 4.4.2.0 保卷升级发现与修复

- **升级前初态**：`sconnect` 库 `sc_schema_settings.schema_version = 4004001000`（`PE`），`simulation_history` 表数量为 `0`，保留 1 个既有 `SYS_ADMIN` 用户。
- **发现的问题**：`deploy/compose.core.yml` 原先启动 `core` 时未传递 `--install.data_dir`，容器内默认路径 `/usr/share/sconnect/data` 不存在，导致 `SystemPatchApplier` 无法定位 `upgrade/lts/4.4.2.0/schema_update.sql`，数据库版本停留在 `4004001000` 且未建表。
- **修复与复验**：在 [deploy/compose.core.yml](../../../../deploy/compose.core.yml) 为 `core` 补充 `--install.data_dir=/workspace/deliverable/core/src/application/src/main/data`，并在 [deploy/tests/test_simulation.py](../../../../deploy/tests/test_simulation.py) 增加离线回归断言。重建启动 `deploy-core-1` 后，`MigrationService` 发现 9 个迁移并输出 `Version increased from 4.4.1.0 to 4.4.2.0` 与 `System data patch update completed successfully`；升级后 `schema_version = 4004002000`，`simulation_history` 表已建立，既有 `SYS_ADMIN` 完整保留，`console` 代理 `/api/noauth/setup/state` 返回 `200 {"status":"READY"}`。

## 3. 安全与依赖检查（SEC-01 / SEC-02 / SEC-03）

脚本：[tests/security/check_runtime_security.py](../../../../tests/security/check_runtime_security.py) · 原始脱敏输出：[evidence/security.json](evidence/security.json)

| 检查项 | 结果 | 关键观测 |
|---|---|---|
| SEC-01 端口与网络 | **PASS** | `deploy-simulation-1` 位于 `sconnect_net`，宿主机发布端口数 `0`；`core`(28280)、`console`(28100) 及 8 个基础设施容器全部仅绑定 `127.0.0.1`；从 `deploy-core-1` 访问 `http://simulation:8080/health` 返回 `200`。 |
| SEC-02 镜像与依赖 | **PASS** | `deploy-simulation-1` 以非 root `10001:10001` 运行；`pip check` 输出 `No broken requirements found.`，共 32 个已安装包（含 `pandapower 3.5.6`、`Flask 3.1.3`、`waitress 3.0.2`）。仓库 `check_evidence.py` 在 `2e1db8d` 检查 623 份文本，共 126 处复核提示（主要为 B2 测试/DSH 归档赋值模式及 U2 三张待人工核对截图），无新增本地私有文件跟踪。 |
| SEC-03 接口校验与防泄漏 | **PASS** | 16/16 用例全部通过：匿名访问 `401`、超限 4097B `413 PAYLOAD_TOO_LARGE`、错误媒体类型 `415 UNSUPPORTED_MEDIA_TYPE`、未知算例及路径穿越 `404 UNKNOWN_CASE`、倍率越界/类型错/伪造 `tenantId`/重复键及非法分页/UUID 均为 `400 INVALID_INPUT`；所有响应 0 堆栈/SQL/内网地址/路径泄漏；入口拒绝前后历史条数保持 `1 -> 1` 不变。 |

> 角色与跨租户隔离功能测试结果引用 2 号 B2（`records/sprint-2/B2/20261217-sprint2/README.md`）与 4 号独立测试回归（PR #43）。

## 4. 性能测试（PERF-01 / PERF-02）

脚本：[tests/performance/run_perf.py](../../../../tests/performance/run_perf.py) · 原始脱敏输出：[evidence/performance.json](evidence/performance.json)

- **配置**：`caseId=two-bus-20kv-v1`，`loadFactor=1.25`，并发阶梯 `1 / 2 / 4 / 8`，每阶段持续 `20 s`（PERF-01 预热 `10 s`，PERF-02 预热 `5 s`）。
- **业务成功判据**：`PERF-01` 同时要求 HTTP 200、合法 UUID `runId`、`converged=true`、节点电压与线路负载率均在 G0 v2 绝对容差内（`1e-8` p.u.、`1e-5` 个百分点）；`PERF-02` 要求 HTTP 200 且 `totalElements` 前后恒等于 `505`。

### PERF-01：`POST /api/simulation/run`

| 并发 | 请求数 | 业务成功 | 错误率 | 吞吐 (RPS) | P50 (ms) | P95 (ms) | P99 (ms) | Max (ms) | `core` 内存 | `simulation` 内存 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 1 | 92 | 92 | 0.0% | 4.55 | 173.90 | 233.13 | 267.83 | 267.83 | 1.861 GiB | 176.0 MiB |
| 2 | 108 | 108 | 0.0% | 5.37 | 312.53 | 393.70 | 457.20 | 466.00 | 1.951 GiB | 172.3 MiB |
| 4 | 130 | 130 | 0.0% | 6.37 | 556.94 | 745.47 | 771.92 | 775.81 | 1.863 GiB | 165.0 MiB |
| 8 | 134 | 134 | 0.0% | 6.37 | 1188.61 | 1367.74 | 1423.21 | 1428.94 | 1.887 GiB | 163.3 MiB |

### PERF-02：`GET /api/simulation/history?page=0&pageSize=20`（固定 505 条记录）

| 并发 | 请求数 | 业务成功 | 错误率 | 吞吐 (RPS) | P50 (ms) | P95 (ms) | P99 (ms) | Max (ms) | `core` 内存 | `postgres` 内存 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 1 | 298 | 298 | 0.0% | 14.89 | 28.09 | 44.55 | 62.61 | 95.69 | 1.812 GiB | 76.23 MiB |
| 2 | 449 | 449 | 0.0% | 22.39 | 36.84 | 66.72 | 112.93 | 203.56 | 2.245 GiB | 73.05 MiB |
| 4 | 554 | 554 | 0.0% | 27.61 | 58.50 | 121.78 | 160.62 | 193.85 | 1.818 GiB | 72.16 MiB |
| 8 | 571 | 571 | 0.0% | 28.41 | 147.60 | 284.47 | 373.06 | 412.13 | 2.146 GiB | 74.36 MiB |

**瓶颈分析**：`PERF-01` 在 4 并发与 8 并发均饱和于 `6.37 RPS`，延迟随并发近似线性增长，瓶颈在单副本 `simulation` 容器（Waitress 2 线程 + Python GIL + 单线程 OpenBLAS 下每次独立建模求解 pandapower）；期间 `simulation` 内存稳定在 `158–176 MiB`，无内存增长趋势。`PERF-02` 受益于 `idx_simulation_history_owner_page` 复合索引，8 并发下达 `28.41 RPS`、P95 `284.47 ms`，测试前后记录数均为 `505`。

## 5. 故障恢复与高可用核查（REC-01 / REC-02 / HA-01）

脚本：[tests/resilience/run_resilience.py](../../../../tests/resilience/run_resilience.py) · 原始脱敏输出：[evidence/resilience.json](evidence/resilience.json)

### REC-01：停止并重启 `deploy-simulation-1`（保卷）

- **基线**：`baselineRunId = bce3f405-1b89-427c-b90b-0d1e99854e4f`（200，255.8 ms），故障前历史 `506` 条。
- **故障窗口**（`stopUtc = 2026-12-19T08:32:41.746Z`）：
  - 连续 3 次 `POST /api/simulation/run` 均返回 `504 SIMULATION_TIMEOUT`（延迟 `2024.8–2032.2 ms`，命中 `simulation.connect-timeout-ms=2000`，复现并解释了 [#30](https://github.com/k0mondor/SE-Testing-Lab/issues/30) 中停容器导致 Docker 桥接网络丢包超时的现象）。
  - 故障期间原平台 `GET /api/auth/user` 返回 `200`（54.1 ms），已有历史详情 `GET /api/simulation/history/{baselineRunId}` 返回 `200`（185.1 ms），且 3 次失败请求均已落库（历史 `506 -> 509`）。
- **恢复窗口**（`startUtc = 2026-12-19T08:32:52.318Z`）：
  - 容器启动初期 Waitress 尚未监听 8080 端口，前 2 次探测立即收到 TCP RST，返回 `503 SIMULATION_UNAVAILABLE`（`65.1 ms`、`27.2 ms`）。
  - 距启动 **4.60 s**（`08:32:56.920Z`）首次求解成功（200，198.0 ms）；**6.06 s**（`08:32:58.376Z`）容器健康检查变为 `healthy`；**7.45 s**（`08:32:59.767Z`）连续 3 次求解成功。恢复后历史总数 `514`，基线详情可读（200）。

### REC-02：保卷重启 `deploy-core-1`

- **时间窗**：`restartUtc = 2026-12-19T08:33:00.146Z` → `/api/noauth/setup/state == READY` 于 `08:33:53.961Z` 恢复，中断耗时 **53.82 s**（期间 23 次探测不可用）。
- **数据完整性**：重启前后历史总数保持 `514 -> 514`，重启前最新记录详情（`71633ad9-f23f-4cb8-824f-3fc5134ea635`）返回 `200`，重启后再次提交 `loadFactor=1.25` 成功（200，410.3 ms），历史增至 `515`。

### HA-01：多副本故障切换评估

- **状态**：**BLOCKED（单副本部署限制）**。
- **差距说明**：当前 `deploy/compose.core.yml` 与 `deploy/compose.simulation.yml` 仅部署单副本 `deploy-simulation-1` 与单副本 `deploy-core-1`，无内部反向代理或主动健康摘除负载均衡器。按任务书规定，上述单容器重启结果仅证明故障恢复能力（REC-01/02），不作为高可用证明。
- **改进建议**：若 Sprint 3 需在单机 Docker 验证 `simulation` 故障自动切换，建议在 `sconnect_net` 中增加双实例 `simulation-1`/`simulation-2` 与轻量 Nginx upstream（`max_fails=1 fail_timeout=5s`），由组长确认后在 E3 实测停一留一自动接管。

## 6. 限制与下一步

- 压测时长为每并发阶梯 20 秒（累计 464 次仿真运行 + 1872 次历史查询），适用于单机 Docker 阶段基线；若组长冻结更长采样窗口（如 120 秒）或正式阈值，将在 Sprint 3 E3 复测。
- 当前验证在已初始化并保卷升级的本地 Docker 环境执行；Sprint 3（12/20 固定环境、12/22–23 E3）将针对三节点多算例（`three-bus-20kv-v1`）与 4.4.3 迁移在干净单机环境复验。
