# S2-4号-X-20261220 · X 线原平台回归 DSH 记录报告

任务书标题 `S2-537762a-X`；执行日期 2026-12-20；实际工作区 HEAD `55932a94a6ad3f0852689353af19301a8d302fb5`（执行前后复核）。原版 4.4.1 只读源 `meterials/code`，锚点 `6571b22df72030b6defaa6fe4d2ed2ed72510346`；任务标注的 `537762a` 与阶段2候选 `be66b19` 仅作版本背景，本次未宣称其运行时通过。

## 1. 四角色与会话（均为本次 X 线自己的 DSH 会话）

| 角色 | 预设 | 会话 ID | 导出 |
|---|---|---|---|
| 项目经理（主） | `project-manager` | `session-278b345e-32be-4086-ab5a-f069ef50bb66` | [project-manager.md](sessions/project-manager.md) |
| requirements | `requirements-analyst` | `985e79b2-0834-41db-b531-1e3e32508c4d` | [requirements.md](sessions/requirements.md) |
| developer | `developer` | `6c22f859-e64b-498f-b9f2-676fc774b3bd` | [developer.md](sessions/developer.md) |
| tester | `test-engineer` | `09320fa9-b7dc-4ae3-969e-acc448c0fb52` | [tester.md](sessions/tester.md) |

三个子会话 `parentSession` 均指向主会话，预设/工具调用/可见结果见 [sessions/index.json](sessions/index.json)。未引用其他成员 U2/B2/S2 会话或索引作为本次记录。
过程更正：首次创建子角色时漏传 `agent_preset`，已保留于 `X-20261220-superseded-missing-preset/` 并以正确预设重跑；本报告、runner 证据与归档会话均只采用上表会话。

## 2. 首次盲判（合成观察，不计系统通过）

tester 先封存原始输出 [first-output/tester-first-judgment.md](first-output/tester-first-judgment.md)，原样写入 `records/sprint-2/T2/dsh/X-首次判断.csv`（未覆盖原始模板）。结论：X-01 无效、X-02 证据不足、X-03 无效、X-04 通过。四条均为合成观察，不计入真实系统测试通过数；requirements 按独立规则推导结果与之一致，但未据盲判修改用例。

## 3. 真实系统测试与入口自检

| 用例 | 类型 | 结果 | 证据 |
|---|---|---|---|
| X-R-01 原版 4.4.1 静态契约 | 真实系统静态测试 | 通过：API 10、PARITY 7、UI 6，共 23 项，skipped=0，exit 0 | [results.json](evidence/X-R-01/run-01/baseline/results.json) |
| X-R-02 候选 app 静态契约对照 | 真实系统静态测试（当前 HEAD 55932a9） | 通过：23 项，skipped=0，exit 0；与 X-R-01 状态一致；仅当前工作区静态对照，不等同阶段2候选运行时通过 | [results.json](evidence/X-R-02/run-01/app/results.json) |
| X-R-03 登录/当前用户/刷新/退出 | 运行时对照 | **阻塞/未执行**：无原版 4.4.1 实例；仅共享 deploy 实例且版本未确认；无专用账号凭据 | [blocked.txt](evidence/X-R-03/blocked.txt) |
| X-R-04 设备 HTTP transport 上报 | 运行时对照 | **阻塞/未执行**：28081 无监听、无 HTTP transport；无设备凭据/管理员令牌/原版实例 | [blocked.txt](evidence/X-R-04/blocked.txt) |
| X-R-05 规则链触发/过滤/派生 | 运行时对照 | **阻塞/未执行**：HTTP transport、原版实例、专用管理员/设备凭据及规则链权限不具备 | [blocked.txt](evidence/X-R-05/blocked.txt) |
| X-R-06 控制台展示/更新/分配可见性 | 运行时对照 | **阻塞/未执行**：无原版实例、专用账号、预置设备/仪表盘数据，无 Playwright/真实浏览器断言会话 | [blocked.txt](evidence/X-R-06/blocked.txt) |
| X-R-07 入口识别零发现/全跳过 | 离线合成入口自检 | 通过（测试材料自检，不计系统通过数） | [02-green.stderr.txt](02-green.stderr.txt) |
| X-R-08 入口识别关键断言跳过/正例/失败例 | 离线合成入口自检 | 通过（测试材料自检，不计系统通过数） | [02-green.stderr.txt](02-green.stderr.txt) |

统计：真实系统用例 6 条中静态通过 2、失败 0、阻塞/未执行 4；离线入口自检 2 条通过但不计入系统通过数；两类均未发现产品缺陷（运行类未执行，不能推断无缺陷）。
覆盖缺口：登录、设备上报、规则触发、展示及原版/候选运行时对照全部阻塞；MQTT/CoAP/LwM2M/SNMP、edgeruntime 未覆盖；productservices 原版为占位，不适用；静态 23 项只证明源码级契约。

## 4. 流程、修改与边界

- requirements 会话（985e79b2）设计 8 条用例；PM 复核记录及前后差异见 [review/requirements-review.md](review/requirements-review.md)、[review/requirements-changes.diff](review/requirements-changes.diff)。
- developer 会话（6c22f859）仅做只读环境调查并新增最小测试材料 `harness/x_entry_gate.py`；tester 先写冻结测试（红测退出码 1，原因 `ModuleNotFoundError: No module named 'harness'`），lead 核实后 `confirm-red`，实现后绿测退出码 0、8 项测试通过、测试指纹未变。改动与冻结见 [evidence/red-review.md](evidence/red-review.md) 与 [review/changes-summary.md](review/changes-summary.md)。
- runner 阶段：init → requirements → red → confirm-red → green → handoff ×3 → deliver ×3 → finalize；state=`ready-for-human`、finalized=true、retries=0，详见 [state.json](state.json)、[events.jsonl](events.jsonl)、[report.md](report.md)（runner 自动生成）。
- 交接正文在 [handoff/](handoff/)；结果清单在 [cases/x-results.csv](cases/x-results.csv)；模板列定义来自 `发给4号/真实用例模板.csv`，原始模板与 task-packets 未覆盖。
- 未修改 `meterials`、`app` 源码；未提交/推送 Git；未读取密钥、.env 或容器环境变量；会话导出仅按四个会话 ID 精确读取并脱敏，排除了 reasoning、系统提示与传输事件。
- runner 只是本地证据与阶段记录，不构成 DSH 硬隔离；`ready-for-human` 表示可交人工复核，不等同验收通过。

## 5. 解除阻塞所需

需要提供：原版 4.4.1 与候选各自隔离的 core/console/HTTP transport 实例及版本/SHA；专用租户管理员、客户用户、设备凭据；预置设备/规则链/仪表盘与 Playwright 环境。缺项期间 X-R-03~06 保持阻塞/未执行，不补造通过。
