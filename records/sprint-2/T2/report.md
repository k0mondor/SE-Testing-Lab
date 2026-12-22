# Sprint 2 T2 测试报告

日期：2026-12-22；负责人：同学 4。

## 当前结论

本报告保留同学 4 本人执行与组长独立复验的身份边界。PR #61 已在第二阶段独立部署环境补充三账号隔离、Y 线 16 组接口、历史分页、浏览器、故障恢复和换号复验；这些结果可引用，但不计为同学 4 本人独立执行。

## 数量汇总

- T2 原 8 组接口检查：组长独立复验通过，引用 [PR #61](https://github.com/k0mondor/SE-Testing-Lab/pull/61)；不计为同学 4 本人独立通过。
- X DSH 合成盲判 4 条：无效 2、证据不足 1、通过 1；不计真实系统通过。
- X 真实/静态用例：静态通过 2 组、运行阻塞 4 组、入口自检通过 2 组（不计系统通过）。
- Y DSH：首次盲判已封存；原本人执行记录 16 条阻塞，组长随后独立复验 Y-R-01～16 接口部分通过，预期已按 `reference_values(f)`、百分数单位和容差修订，详见 [组长复验引用说明](leader-recheck-20261222.md)。
- INT DSH：本人独立会话已完成，见 [INT-20261222](dsh/INT-20261222/)。首次盲判 4 条已封存；真实用例 25 条阻塞、1 条未执行、0 条通过，不引用其他同学材料。

## 真实浏览器记录

详见 [browser-20261220.md](browser-20261220.md)：B 账号完成默认 `1.0`、`0.5`、`1.5` 三次运行、历史详情检查和前端 `1.51` 非法输入拒绝。每次运行的 runId、页面结果和限制均已记录。

## DSH 状态

- X：本人的四角色会话已导出；红测因缺门禁模块失败，补齐 `harness/x_entry_gate.py` 后绿测 `Ran 10 tests, OK`。X-R-01/02 的原版/当前 HEAD 静态契约各 23 项通过；X-R-03~06 因无隔离原版、专用账号/设备凭据或 HTTP transport 阻塞。
- Y：独立会话和材料见 [dsh/Y-20261221](dsh/Y-20261221/)；真实系统执行仍阻塞。
- INT：完整材料见 [dsh/INT-20261222](dsh/INT-20261222/)，环境不可用导致真实执行阻塞。
- DSH 索引见 [dsh-index.md](dsh-index.md)。

- 组长独立复验见 [PR #61](https://github.com/k0mondor/SE-Testing-Lab/pull/61)；账号与版本状态见 [account-version-status-20261221.md](account-version-status-20261221.md)，FINAL 初稿见 [FINAL-draft.md](FINAL-draft.md)，INT 报告见 [dsh/INT-20261222/INT-report.md](dsh/INT-20261222/INT-report.md)。

## 未宣称通过的项目

本人没有安全可用的工程师 API Token，因此没有把组长的 `verify_t2_contract.py` 三账号结果写成本人现场执行结果。组长复验已覆盖同/跨租户隔离、分页、并发、浏览器和故障恢复；INT DSH 已完成但真实环境不可用；[组长原版对照](../leader/20261222-review/baseline/README.md)已补 X-R-03～06，保留两项失败。
