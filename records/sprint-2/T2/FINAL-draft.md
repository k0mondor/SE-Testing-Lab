# Sprint 2 FINAL 初稿（仅第二阶段）

本稿只引用已有证据，不执行第三阶段 T11/T12/FINAL 全量回归。

| 用例域 | 唯一 ID/来源 | 脚本或记录版本 | 当前状态 | 待补项 |
|---|---|---|---|---|
| BASE 原版静态回归 | `BASE-STATIC-API/PARITY/UI`；`tests/baseline/run_offline.py` | X DSH 实际 HEAD `2da00ec`；原版源码锚点按 X 报告记录 | 通过：23 项静态断言 | 运行对照见下方 X 线 |
| SIM 浏览器/接口复验 | `SIM-DEFAULT`、`SIM-BOUNDARY`、`SIM-RANGE`、`SIM-HISTORY`；Y-R-01～16 | 组长独立复验 PR #61，`537762a` 隔离环境 | 通过：Y 接口 16/16、浏览器运行/详情/换号、分页和排序通过 | 保留本人首测阻塞和组长复验的身份区分 |
| SIM API 契约与租户隔离 | `SIM-TYPE`、`SIM-PAGING`、`SIM-TENANT-LIST`、`SIM-TENANT-DETAIL` | PR #61 `final.log`、`verify_t2_contract.py` | 通过：三账号隔离、非法不落库、重复/并发、分页通过 | 未覆盖所有反向组合；不计为本人独立执行 |
| X 原平台回归 | `X-R-01`~`X-R-08`；`dsh/X-20261220/X-report.md` | X DSH `ready-for-human`；红/绿门禁均留档 | 静态 23 项通过；运行项 X-R-03~06 阻塞 | [组长原版对照](../leader/20261222-review/baseline/README.md)每版 2 通过、2 失败 |
| INT/故障恢复 | [INT-20261222/INT-report.md](dsh/INT-20261222/INT-report.md)、PR #61 `ui2.log`、`switch.log` | 本人 INT DSH + 组长独立复验 | DSH 真实环境阻塞；组长故障恢复通过 | 保留环境阻塞；组长复验不覆盖全部 INT 用例 |

## 阶段统计口径

- T2 原 8 组接口检查：4 组浏览器部分通过，4 组未执行；本次不写“8/8 独立通过”。
- X DSH 合成盲判 4 条：X-01 无效、X-02 证据不足、X-03 无效、X-04 通过；不计系统测试通过数。
- X 真实/静态用例：2 组静态通过，4 组运行项阻塞，2 组入口自检通过但不计系统通过数。
- INT 独立会话已交。组长补测发现 X-R-04 畸形输入状态码与 X-R-06 撤销分配后数据可见性两项问题，两版一致，待复测。
- INT DSH 合成自检 25/25、变异 22/22 仅证明测试工装有效，不计系统通过；真实执行保持 0 通过。
