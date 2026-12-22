# Y-report — S2-4号-Y-20261221（Y 线独立 DSH）

- 任务：同学4 Sprint 2 T2 · Y 线独立 DSH（任务包标题 S2-537762a-Y）；仓库 SHA `2da00ec5e85db2cc912efe17260424304b344fdb`。
- 环境：Darwin 25.6.0 arm64 / Python 3.14.6 / Node v24.23.0；无仿真服务或 API 入口、无工程师账号、无目标服务版本锁定、Docker 不可用（`logs/env-probe.txt`）。
- 四角色会话：lead（PM）`session-d26300c8-c601-4ab7-9cf8-1485462ca2b2`；requirements `24adc7b2-1b20-45ae-826f-5565bb09aaab`；developer `bfd63b47-7254-4c63-a5df-ff0a2892b71d`；tester `6891ae12-fca3-4f5f-8ffa-18a325ddecfa`。
- 只读边界：仅读任务包 Y.md、Y-首次判断.csv 模板、真实用例模板.csv、evidence_runner.py、05-functional-testing.md 及本线产物；未读 X/INT/其他成员记录、`agent-team/.runtime`、`.env`、密钥、`meterials`；未修改 `meterials`；未 git commit/push。

## 1. 盲判（合成观察，不计真实通过数）

Y-01 通过 / Y-02 失败 / Y-03 通过 / Y-04 通过。已原样封存于 `records/sprint-2/T2/dsh/Y-首次判断.csv` 与 `first-output/`（两份字节一致，sha256 `f22f4de2…b9645`）；空白模板未覆盖（sha256 `a2d9505a…368d3`）。

**保留风险**：Y-03 的“通过”基于 tester 假设倍率区间 [1.0,1.5]；requirements 独立设计采用候选 H1=[0.5,1.5]（0.5 应合法，待契约锁定确认）。Y.md 未给数值契约且只读范围不含契约文档，二者冲突如实保留，Y-03 相关真实用例 Y-R-04 标注“契约确认前停止改期”，不据此判真实系统缺陷。Y-02（字符串 "1.0" 被 200 放行）依据充分但同属合成观察。

## 2. 真实用例与执行（真实通过数 = 0）

- requirements 设计 16 条（Y-R-01~16，去重 ID Y-DUP-01~16）：省略/默认倍率；上界 1.5/1.51、下界 0.5/0.49；字符串/布尔/空值/非有限数；合法与非法历史写入差异；交替、重复、并发（分开）；节点/线路 ID 与页面单位（独立公式、容差/修约）；工程师角色。数值预期不编造参考原值，边界 H1 标注待锁定契约确认。
- 执行：`真实用例.csv` 16 条全部 **阻塞**（通过 0、失败 0、未执行 0）；原因均为无仿真服务/API 入口、无工程师账号、无目标服务版本与独立参考锁定；证据 `logs/env-probe.txt`；缺陷ID=无、复测=不适用。**未虚构任何真实执行结果。**

## 3. 本地可运行检查（非真实系统结果）

`tests/run_y_checks.py` 退出码 0，11/11 通过（`logs/runnable-checks.json`）：独立公式/页面单位、节点与线路 ID 区分、候选边界 H1、类型规则、交替/重复/并发期望计数、最终 CSV 完整性、盲判封存与模板保护、环境阻塞事实、交付物完整性。真实系统通过数仍为 0，合成盲判不计入。

## 4. 门禁与证据

- runner：init → requirements → red（run 1：26 tests / 15 failures，均为最终 CSV、logs、材料缺失，无 ERROR）→ confirm-red → green（run 2：26 tests OK，exit=0）→ stage=human-review、runs=2、retries=0；测试冻结后未修改（`diff/04`）；保护文件前后哈希一致（`diff/03`）。
- 交付物：`README.md`（索引）、`真实用例.csv`、`requirements/`、`first-output/`、`handoffs/`、`sessions/`、`diff/01~04`、`logs/`、`tests/`、`tools/build_materials.py`、脱敏 `会话导出.md`、`人工复核.md`、runner `report.md`；三份角色交付经 `deliver` 并由 `finalize` 校验（最终以 `state.json`、`events.jsonl`、`report.md` 为准）。
- 未决：契约/版本未锁定；真实系统执行与 16 条用例补测阻塞；Y-03 下界假设冲突待人工裁决。runner 终态 ready-for-human，**最终人工验收待确认**。
