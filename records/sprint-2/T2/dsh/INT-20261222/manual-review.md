# 人工复核记录（lead / PM）

- 任务：S2-4号-INT-20261222（同学4 Sprint 2 T2 INT 线独立 DSH）
- 复核时间：2026-12-22（Asia/Shanghai）
- 版本：分支 `test/26-functional-sprint2`，HEAD `090deff7a42f4bfe006a89139312aa722c64fa4d`；契约 G0 v2（`docs/simulation-contract-v2.md`）
- 复核人：lead（项目经理）；被复核角色：requirements-role、developer-role、tester-role

## 1. 首次盲判封存（通过）

- tester 仅读允许输入（INT.md、空白模板、真实用例模板、契约、功能测试任务书），未接触 requirements/harness/真实执行材料；在本任务 requirements 与真实测试设计前完成并封存。
- 判断值仅用 `通过/失败/无效/证据不足`：INT-01 通过、INT-02 失败、INT-03 失败、INT-04 通过；理由对应契约 §1/§3/§4。
- 根 `records/sprint-2/T2/dsh/INT-首次判断.csv` 与 `first-output/INT-首次判断.csv` 字节一致，SHA-256 均为 `d50be342e4b7f96d6ff3c29dcc466d60a073e169031e5bbf80d8387ca8e2df26`；task-packets 模板哈希 `d2159d8a…` 未变；封存时间 2026-12-22T07:38:26Z（见 `first-output/SEALED.txt`、`first-output/integrity.txt`）。
- 盲判中的 INT-02/INT-03“失败”是对合成观察的纸面判断，不是真实系统缺陷；未计入系统通过/失败/缺陷数。

## 2. 需求、角色决策与测试设计（通过）

- `requirements/requirements.md`：8 条需求（194 汉字），覆盖三接口认证/角色、入口拒绝零写入、受理后成败落库、列表/详情/分页/排序、同租户/异租户隔离、换号、停服/恢复/重启、真实证据与阻塞规则。
- `requirements/role-decisions.csv`：7 类角色（匿名、系统管理员、租户管理员、普通用户、同租户 A/B、异租户 C）× 三接口，与契约 §1/§3/§4 一致；明确拒绝不落库、仅受理 POST 记一条历史、B/C 对 A 记录与不存在记录统一 404。
- `requirements/test-design.md`：含等价类/边界、状态转换、故障注入（504 与 503 区分、422/502/500/503/504）、独立预期（数值表/容差/排序/计数/响应等价）、停止条件与证据口径；明确静态/合成不计系统通过数。

## 3. 工装 TDD 与合成自检（通过，仅工装范围）

- 测试修订：lead 复核 v1 后提出 3 项补充（成功响应严格键集、真实默认 5s/2s 常量、UUID 大写等价）；`changes/developer-tests-v1-to-v2.diff` 为 +33/-0；v1 快照保留在 `changes/developer-tests-v1.py`。理由与差异完整。
- Red：`evidence_runner red` 后测试退出码 1，stderr 为 `ModuleNotFoundError: No module named 'int_harness'`，确认为工装尚未实现的功能失败，非环境/断言错误；`confirm-red` 记录明确；测试哈希冻结为 `611fa8e3…4d49`。
- Green：实现段未改冻结测试；官方 `evidence_runner green` 退出码 0，`Ran 10 tests in 22.643s`、`OK`，stage=human-review、retries=0、runs=2；`state.json` 中测试哈希与文件一致。
- 合成自检（lead 复跑并留档）：`--selfcheck` 退出码 0；参考桩 25/25 通过；22/22 命名变异被预期检查集合精确命中；`mode/label=synthetic_selfcheck`、`counts_as_real=false`。**该结果只证明工装与断言能检出这些合成偏离，不计入真实系统通过数。**
- 限制：工装真实模式对真实目标仅 11 项可自动执行，14 项需下游调用计数/故障注入/固定数据集/重启等外部证据，固定标阻塞；令牌获取不在工装范围；本轮不声称已对真实系统完成验证。

## 4. 真实用例与执行（接受为阻塞/未执行，不计通过）

- `real-cases.csv`：26 条、14 列 = 模板 12 列原顺序 + 末尾追加 `前置条件,操作`；任务 ID 统一；去重 ID 26 个互不重复；覆盖 R1–R8：权限 01–04、正常数值 05–06、入口零写入 07–08、历史 09–12、分页排序 13–16、隔离 17–18、换号 19–20、故障/停服/恢复/重启 21–26。
- 执行状态：**阻塞 25、未执行 1（INT22-20 浏览器换号）、通过 0、失败 0**；`实际` 均为环境阻塞/未执行说明，无真实响应或数值被虚构；`缺陷ID=无`、`复测=不适用`。
- 环境证据：`real-run/readiness/`（Java 运行时不可定位、mvn 缺失、Docker daemon 不可达、8080/8081/3000/5173 连接拒绝、无 5432/3306/6379 监听、无 Core/DB/仿真进程、无账号令牌）；两次真实模式运行（缺配置、目标 `127.0.0.1:8080` 不可达）均退出码 1、`total=25/通过0/失败0/阻塞25`、`counts_as_real=true`、`synthetic_selfcheck_counted=false`，均未产生真实业务响应。
- 静态契约检查 10 tests OK 仅作版本/声明补充，已明确不计入系统通过数。
- 真实验证结论：**本轮真实系统通过数 0，失败 0，缺陷观察 0，复测不适用**；阻塞原因均为环境/账号/服务不可用，符合“不虚构、停下并报告阻塞”的要求。
- 修改差异：`real-cases-draft.csv` → `real-cases.csv` 的差异保存为 `changes/real-cases-v1-to-final.diff`（填写实际/状态/证据/缺陷/复测，统一“隔离实例就绪”措辞）；草稿保留未覆盖；定稿 SHA-256 `ab98e4b20e7f0bf3d4746b43d1bc687abf01f92ec6c9f64494832eede2c6c44d`。

## 5. 过程与范围核对

- 只读取任务允许的现有输入文件；未读取 X/Y 结论、其他成员 DSH、`INT-20261221-blocked`、密钥、`.env`、`agent-team/.runtime` 内容；`meterials` 仅做过目录名探测，未读取内容、未修改。
- 未修改 `app/`、`meterials`、`task-packets`、模板、首判与 `first-output`；未提交或推送 Git；证据根目录外仅新增根 `INT-首次判断.csv`（任务要求），并保留模板。
- 四角色会话：lead `session-6ca490f6-6e0e-48b1-8dfe-29236ccf667d`；requirements-role `d003402f-c2d8-4355-9818-52750076b584`；developer-role `b301e434-1e11-4e17-9a90-da844908370a`；tester-role `1bdfb582-6c68-43b1-8f73-c2ecd421c06f`。会话导出为角色自记录脱敏转录（未读取 `.runtime`，非 DSH 原生导出），工具调用、交接、命令原始输出均已归档。
- evidence_runner 仅证明工装 TDD 门槛与交付文件哈希，不等同于 DSH 硬隔离，也不代表真实系统通过；最终验收仍需人工/真实环境复核。

## 结论

复核通过并接受归档；**真实系统验证因环境不可用仍为阻塞，不计通过**；无未关闭的复核修改项。下一轮在具备隔离实例、四类账号、下游故障注入与页面构建后，按 `real-cases.csv` 执行并补真实证据与复测。
