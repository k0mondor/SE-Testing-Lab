# Sprint 2 运行索引

2026-12-15 首次登记。按 [R09/T09](../../docs/requirements.md) 跟踪负载倍率。当前仅有模块候选和容器内复跑，尚未形成完整业务版本。

| 任务与作者 | 版本和材料 | 状态 |
|---|---|---|
| S2 倍率 · 1 号 Thorns-06 | [#17](https://github.com/k0mondor/SE-Testing-Lab/issues/17) · [PR #18](https://github.com/k0mondor/SE-Testing-Lab/pull/18) · `2ead691` · [模块报告](https://github.com/Thorns-06/SE-Testing-Lab/blob/2ead691e0a9e18a2c215d24e988705a7a79230af/records/sprint-2/S2/20261215-factor/README.md) · [真实传输](https://github.com/Thorns-06/SE-Testing-Lab/blob/2ead691e0a9e18a2c215d24e988705a7a79230af/records/sprint-2/S2/20261215-factor/integration.txt) · [四角色导出](https://github.com/Thorns-06/SE-Testing-Lab/blob/2ead691e0a9e18a2c215d24e988705a7a79230af/records/sprint-2/S2/20261215-factor/sessions/index.json) | 作者报告 16 项通过，Java 客户端直连仿真容器取得 7 个成功和 4 个输入拒绝响应。 |
| E2 候选复跑 · 5 号 | [独立复跑](E2/20261215-factor/report.md) · [校验清单](E2/20261215-factor/SHA256SUMS.txt) | 同组 16 项在隔离容器通过，不重复计入覆盖数。未改动 Sprint 1 运行环境。 |
| E2 凭据与采集异常 · 5 号 VanadisssSSS | [#23](https://github.com/k0mondor/SE-Testing-Lab/issues/23) · `7f7aeaa` · [首轮报告](E2/20261216-evidence/report.md) · [执行证据](E2/20261216-evidence/evidence/commands.md) · [清单](E2/20261216-evidence/evidence/SHA256SUMS.txt) | 新增 13 项、采集回归 4 项通过。主分支 96 份文本中 4 处提示已核对。原始输出需另行脱敏。依赖、性能、恢复及切换验证待补。 |
| B2 后端 · 2 号 | [Issue #26](https://github.com/k0mondor/SE-Testing-Lab/issues/26) · [PR #27](https://github.com/k0mondor/SE-Testing-Lab/pull/27) · `feat/26-sprint2-history` · [实现与真实验收](B2/20261217-sprint2/README.md) · [接口和限制](../../docs/backend-sprint2.md) · [DSH 四角色](../../records/sprint-2/B2/20261217-sprint2/dsh/README.md) | 已提交 PR、请求组长 review。真实 S1 倍率对照、双租户三人隔离、历史失败留档、同时间戳分页、空库安装与 4.4.1.0 旧库自动升级通过；最终 8 类 32 项模块测试通过，DSH R2 独立复跑 4 类 23 项通过。依赖草稿 PR #18，尚未由组长或同学 4/5 独立验收。 |
| B2 联验反馈 · 2 号 | [Issue #31](https://github.com/k0mondor/SE-Testing-Lab/issues/31) · [Issue #30](https://github.com/k0mondor/SE-Testing-Lab/issues/30) · [PR #27](https://github.com/k0mondor/SE-Testing-Lab/pull/27) · [修复与实测](B2/20261218-review-fixes/README.md) · [接口说明](../../docs/backend-feedback-20261218.md) · [DSH 复核](../../records/sprint-2/B2/20261218-review-fixes/dsh/README.md) | 建号类型错误修复前真实500泄漏、修复后安全400；403/正常建号/激活登录及账号计数通过。停服分类实测：回环关闭立即503，不回应地址约5秒504，保持G0并增加脱敏分类日志。最终37项父回归通过，DSH独立复跑24项通过；Docker最终环境由同学5继续复验。 |
| T2 独立系统验证 · 4 号 Xx0xX17 | 本分支 `tests/e2e/verify_t2_contract.py` · [T2记录](T2/README.md) | 已提交真实 Core 复验入口，覆盖倍率、非法输入、历史、分页和双租户详情隔离；真实执行待统一候选账号，不把依赖成员结果计入本项。 |

2 号已补齐支持 `loadFactor`、历史与正式迁移的 core 候选并提交 PR #27；页面和最终部署仍需与 3、4、5 号在统一版本下联验。性能指标和高可用方案仍需组长确认。
