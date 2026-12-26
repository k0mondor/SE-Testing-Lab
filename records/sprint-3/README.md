# Sprint 3 运行索引

2026-12-26 按主分支 [`6a96b5d`](https://github.com/k0mondor/SE-Testing-Lab/commit/6a96b5d94d0595bc60929a250c9e8b52c0f1c64f) 核对。[#55](https://github.com/k0mondor/SE-Testing-Lab/issues/55) 已关闭，S3 四份会话按 Git 原始字节复验 **4/4 通过**。[#66](https://github.com/k0mondor/SE-Testing-Lab/issues/66) 的独立验收待收，[#77](https://github.com/k0mondor/SE-Testing-Lab/pull/77) 的 HA-01 四角色脱敏记录待审。

[#67](https://github.com/k0mondor/SE-Testing-Lab/issues/67) 指定业务候选 `8d740a1`、归档基线 `77d23d4`。下表按各次实际执行版本记录。此前 #58、#56、#53 已合并。[候选复验](E3/20261220-integration/report.md)、[归档复核](E3/20261221-archive/report.md)和[主分支复验](E3/20261221-main/report.md)保留当时结果。

| 任务与作者 | 来源与材料 | 状态与缺项 |
|---|---|---|
| S3 仿真 · 同学 1 | [#50](https://github.com/k0mondor/SE-Testing-Lab/pull/50) · [实现与 13 项 HTTP 联调](S3/20261219/README.md) · [会话索引](S3/20261219/sessions/index.json) · [修订说明](S3/20261219/audit55/README.md) · [5 号复验](E3/20261224-audit55/report.md) | 与 B3 联验的 5 份源文件一致。[#65](https://github.com/k0mondor/SE-Testing-Lab/pull/65) 合并后 [#55](https://github.com/k0mondor/SE-Testing-Lab/issues/55) 已关闭。混合换行造成的两条索引差异已修正，四份正文未改。`77d23d4` 与 `6a96b5d` 均为 4/4 |
| S3 三节点质量校验 · 同学 1 | [#71](https://github.com/k0mondor/SE-Testing-Lab/pull/71) · [离线校验](S3/quality/README.md) · [会话索引](S3/quality/sessions/index.json) | 已合并。作者检出 4/4 个变异，正常样本误报 0/2，冻结测试 15/15 通过 |
| B3 多算例后端 · 同学 2 | [#42](https://github.com/k0mondor/SE-Testing-Lab/issues/42) · [#44](https://github.com/k0mondor/SE-Testing-Lab/pull/44) · [迁移与临时下游验收](B3/20261219-sprint3/README.md) · [正式 S1 联验](B3/20261220-official-s1/README.md) · [接口](../../docs/backend-sprint3.md) · [DSH](B3/20261219-sprint3/dsh/README.md) | 已合并。作者报告父回归 56 项、DSH 独立 34 项、临时下游 183 项及 PostgreSQL 空库、升级、重放通过。正式 S1 联验 198 项通过，归档 16/16 匹配。早期 B3 的 [#58](https://github.com/k0mondor/SE-Testing-Lab/pull/58) 已合并，主分支复验 43/43 |
| B3 历史质量收尾 · 同学 2 | [#69](https://github.com/k0mondor/SE-Testing-Lab/issues/69) · [DSH 端到端 TDD 记录](B3/history-quality/README.md) · [四角色会话](B3/history-quality/dsh/README.md) · [外层复核](B3/history-quality/human-review.md) · [#72](https://github.com/k0mondor/SE-Testing-Lab/pull/72) | 已合并。历史响应校验在修复前有 16 项失败、6 项报错，修复后离线复跑 24/24 通过。此前的在线压测按原版本统计 |
| U3 控制台 · 同学 3 | [#53](https://github.com/k0mondor/SE-Testing-Lab/pull/53) · [使用说明](U3/README.md) · [彩排](U3/demo.md) · [历史回归](U3/history-review/README.md) · [DSH](U3/dsh/README.md) | 已合并。5 号在 `e8eed90` 复跑请求测试 22/22，DSH 清单 12/12。#48 保留契约修订，页面实现沿用 #53 |
| U3 迟到响应 · 同学 3 | [#73](https://github.com/k0mondor/SE-Testing-Lab/pull/73) · [首次回归](U3/late-response/README.md) · [#76](https://github.com/k0mondor/SE-Testing-Lab/pull/76) · [新版 runner 复验](U3/late-response-recheck/README.md) | 均已合并。作者在 `934acf8` 复验，同账号先查 A 再查 B，正常和乱序各 3/3 通过。计入页面回归，换号与跨租户验收见 T3 |
| 回归验收工具 · 组长 | [#75](https://github.com/k0mondor/SE-Testing-Lab/pull/75) · [runner 回归模式](runner-regression/README.md) | 已合并。工具测试复跑 25/25。夹具结果与 U3 实机复验分开统计 |
| T3 独立回归 · 同学 4 | [分工和验收要求](../../docs/sprint-3-simulation.md) · [第二轮后续 #54](https://github.com/k0mondor/SE-Testing-Lab/issues/54) · [#66](https://github.com/k0mondor/SE-Testing-Lab/issues/66) | 第二轮 [#57](https://github.com/k0mondor/SE-Testing-Lab/pull/57) 已合并，INT 保留 25 项阻塞和 1 项未执行。待收 T11/T12、INT 补测与 FINAL 逐项结果。5 号配合隔离环境中的 503/504 与恢复核对 |
| E3 部署与归档 · 同学 5 | [#51](https://github.com/k0mondor/SE-Testing-Lab/issues/51) · [#52 首轮预检](E3/20261220-preflight/report.md) · [后续复验](E3/20261220-integration/report.md) · [12 月 22 日全栈实测](E3/20261222-docker/report.md) · [组长复核](E3/20261222-docker/review.md) · [补证与干净部署](E3/20261222-followup/report.md) · [HA-01 实测](E3/20261223-ha01/report.md) · [执行索引](E3/README.md) | `e8eed90` 离线 77/77。[#60](https://github.com/k0mondor/SE-Testing-Lab/pull/60)、[#64](https://github.com/k0mondor/SE-Testing-Lab/pull/64) 已合并，补齐 515 条旧记录的升级证据、重启快照、空库安装、双模型及混合历史复测。[组长已验收双向切换](https://github.com/k0mondor/SE-Testing-Lab/pull/74#issuecomment-8021052903)，详见下表 |

## 归档复核 · 同学 5

- **S3**　[原预检](E3/20261220-preflight/report.md)保留 2/4 的首次结果。[修订后输出](E3/20261224-audit55/verify-77d23d4.txt)对应 `77d23d4`。在仓库根目录运行 `python -B records/sprint-3/S3/20261219/audit55/verify.py 6a96b5d94d0595bc60929a250c9e8b52c0f1c64f` 可核对本次 4/4，退出码为 0。
- **E3**　[归档脚本](E3/20261221-main/verify.py)传入本次主分支的完整 SHA 后，8 份清单 95/95 匹配，S3 会话另计。另核对[主分支](E3/20261221-main/SHA256SUMS.txt)、[全栈](E3/20261222-docker/SHA256SUMS.git.txt)、[补证](E3/20261222-followup/SHA256SUMS.git.txt)、[HA-01](E3/20261223-ha01/SHA256SUMS.git.txt) 和 [#55 复验](E3/20261224-audit55/SHA256SUMS.git.txt)五份清单，共 45/45 匹配。
- **HA-01**　[#74](https://github.com/k0mondor/SE-Testing-Lab/pull/74) 已合并。[runner](E3/20261223-ha01/runner/state.json) 记录交付时的本机摘要，提交前整理了编码、换行和行尾空白。仓库文件按 [Git 字节清单](E3/20261223-ha01/SHA256SUMS.git.txt)核对，25/25 已计入上述 45 项。按[父子会话索引](E3/20261223-ha01/runner/dsh-sessions.json)用本机 DSH 离线重导，四份脱敏文件均与 [#77](https://github.com/k0mondor/SE-Testing-Lab/pull/77) 提交 `97311b6` 一致。

## 非功能实测版本与结论

12 月 22 日单副本环境的 HA-01 记录保留当时的 BLOCKED 状态。双副本切换结果见 HA 行。

| 项目 | 实际版本 | 证据 | 结论 |
|---|---|---|---|
| PERF | `218fd6e`（证据提交 `92d3fd6`） | [双模型性能](E3/20261222-followup/evidence/perf-two-bus.json) · [三节点与混合历史](E3/20261222-followup/evidence/perf-three-bus-and-history.json) | 双模型与混合历史复测错误率 0%。使用当时的 `run_perf.py`，采集早于 #72 的历史响应校验修订 |
| SEC | `e8eed90`（证据提交 `b866936`） | [安全证据](E3/20261222-docker/evidence/security.json) | 25/25 双模型校验通过，响应无堆栈/SQL/内网地址/路径泄漏。沿用 `20261222-docker` 报告范围 |
| REC | `e8eed90`（证据提交 `b866936`） | [恢复证据](E3/20261222-docker/evidence/resilience.json) | 单副本停启与 Core 重启恢复（REC-01/02）通过。HA-01 当时为 BLOCKED，以 HA 行替代 |
| HA | 业务候选 `8d740a1`，实测基于 `77d23d4` 加当时的 HA 改动，#74 合入 `ddac71b` | [最终采集](E3/20261223-ha01/evidence/ha01-failover-final3.json) · [报告](E3/20261223-ha01/report.md) · [Git 字节清单](E3/20261223-ha01/SHA256SUMS.git.txt) | 双向停启均观察到接管和恢复入流，58 次采样全部成功，历史无重复。两次停机前后采样分别间隔约 71 秒、52 秒，无法确定中断时长。仅限仿真层，代理、Core、数据库、宿主机仍为单点 |
