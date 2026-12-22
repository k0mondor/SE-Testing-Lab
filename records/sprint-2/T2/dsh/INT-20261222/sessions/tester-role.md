# tester-role 会话记录（角色自记录，非 DSH 原生导出）

- 会话ID：1bdfb582-6c68-43b1-8f73-c2ecd421c06f
- 角色：tester-role（test-engineer 预设）
- 任务：S2-4号-INT-20261222（同学4 Sprint 2 T2 INT 线独立 DSH）；本轮仅盲判
- 时间：2026-12-22T15:37:53+0800 至 2026-12-22T15:38:07+0800

## 已读输入（仅以下允许文件）
- records/sprint-2/T2/dsh/task-packets/INT.md
- records/sprint-2/T2/dsh/task-packets/INT-首次判断.csv（空白模板）
- records/sprint-2/T2/dsh/task-packets/真实用例模板.csv
- docs/simulation-contract-v2.md
- docs/team-plan/05-functional-testing.md

## 工具调用摘要
- read ×5：上述允许输入，均成功。
- bash：取 DSH_SESSION_ID 并哈希 task-packets 三个文件（exit 0）。
- bash：创建 first-output/ 与 sessions/ 目录（exit 0）。
- write ×2：根目录与 first-output 各一份判断 CSV，内容一致。
- bash：shasum -a 256 核对两份 CSV、模板与 INT.md 哈希；cmp 比对两份 CSV；python3 按 CSV 校验表头与四行；写入 first-output/integrity.txt（exit 0）。
- 未读取其他记录、未运行真实测试、未修改 task-packets、未改 meterials、未提交 Git。

## 四条判断
- INT-01：通过（契约§3：受理后超时 504 SIMULATION_TIMEOUT，写失败状态，失败记录同码无结果）
- INT-02：失败（契约§3：入口倍率错误 400 INVALID_INPUT 且不写历史，观察称新增失败历史）
- INT-03：失败（契约§1/§4：同租户他人详情应为 404 HISTORY_NOT_FOUND，观察为 200）
- INT-04：通过（契约§4：异租户与不存在记录均 404 HISTORY_NOT_FOUND 且统一提示）

## 证据
- 两份 CSV 字节一致，SHA-256：d50be342e4b7f96d6ff3c29dcc466d60a073e169031e5bbf80d8387ca8e2df26
- 模板哈希未变：INT-首次判断.csv d2159d8a…；INT.md 66bc99d4…；真实用例模板.csv 1239b67a…
- 核对输出见 first-output/integrity.txt；会话ID见 sessions/tester-role-session-id.txt；工具调用见 sessions/tester-role-tool-calls.jsonl。

## 交接
本轮盲判已封存；真实用例设计与执行待 lead 后续通知。

## 第二轮（2026-12-22 15:56–15:59）：用例草稿与环境就绪检查

- 会话ID不变：1bdfb582-6c68-43b1-8f73-c2ecd421c06f
- 新读输入（仅白名单）：requirements/requirements.md、role-decisions.csv、test-design.md、handoffs/requirements-to-tester.txt；继续只参考契约与 INT.md。
- 产出：`real-cases-draft.csv`，26 条，14 列（12 列模板原顺序 + 前置条件,操作）；任务ID=S2-4号-INT-20261222；实际/证据/缺陷/复测留空；状态全部“未执行”。
  - SHA-256：0accc8f412f6a15430cad89f9eeca733e2da4ab407514401c61eac95917a4708
- 覆盖映射（用例ID）：权限 01-04；成功数值 05-06；入口拒绝零写入 07-08；历史空态/列表/详情/UUID 09-12；分页排序 13-16；B/C 隔离 17-18；换号 19(API)-20(浏览器)；慢正文/拒连/停服/映射/恢复/重启 21-26。需求覆盖 R1-R7；R8 为执行口径。
- 环境探测：`real-run/readiness/commands.tsv` + 各命令 stdout/stderr（01-15）。
  - 目标提交：090deff7a42f4bfe006a89139312aa722c64fa4d，分支 test/26-functional-sprint2。首次 git 调用因环境缺 GIT_CONFIG_KEY_0 失败（exit 128），以 GIT_CONFIG_COUNT=0 重试成功并留痕。
  - 不可用：java 仅 /usr/bin/java 占位（报无法定位 Java Runtime）；mvn 缺失；Docker daemon 未运行（socket 不存在）；8080/8081 历史接口、/actuator/health 及 3000/5173 均连接拒绝；lsof 无相关监听、无 5432/3306/6379；无 java/simulation/DB 进程。
  - 可用：Chrome/Edge、npx；python3 3.14.6、node v24.23.0、curl、lsof。
  - 静态补充：在 app 运行 `python3 -B -m unittest discover -s script/test -p test_api_contract.py -v`，10 tests OK、exit 0；仅静态检查，不计系统通过数。
- 结论：真实用例执行当前阻塞（harness 未 green；Core/DB/Java/Maven/Docker 不可用）；本轮未执行真实用例。待 lead 通知 harness green 后再按环境复核决定执行或阻塞。
- 未改 first-output、根首判、task-packets 模板、meterials；未读 harness/、X/Y、其他 DSH、.runtime；未启停任何服务。
- 交接：草稿与 readiness 已就绪；等 lead 通知执行环境与 harness green。

## 第三轮（2026-12-22 16:07–16:09）：真实执行与定稿

- 会话ID：1bdfb582-6c68-43b1-8f73-c2ecd421c06f；新读输入仅 harness/README.md（获 lead 明确许可）。
- 真实模式两次（原始证据均在 real-run/）：
  - 干净环境（无 INT_*）：exit 1，summary total=25、通过=0、失败=0、阻塞=25，counts_as_real=true，synthetic_selfcheck_counted=false；blocked_reason=缺少必填配置。命令元信息与输出：real-missing-config.{cmd.txt,exit,stdout.txt,stderr.txt} 及 .json。
  - 目标不可达（INT_BASE_URL=http://127.0.0.1:8080 + 6 个 probe-dummy-* 非真实令牌）：exit 1，同样 25 阻塞，blocked_reason=ConnectionRefusedError [Errno 61]。文件：real-unreachable.*。
- 定稿 real-cases.csv：26 条、14 列；阻塞 25、未执行 1（INT22-20 浏览器换号）、通过 0、失败 0；缺陷ID=无、复测=不适用；实际为环境不就绪/无浏览器自动化原因；原始证据指向 real-run 具体文件。INT22-19 前置 green→就绪。draft 保留未改。
  - SHA-256：ff3f808fab72936ede7d98d996ecab67ef508f70e7a7d0bbf8b9f6dd3852101f
  - draft SHA-256 仍为 0accc8f412f6a15430cad89f9eeca733e2da4ab407514401c61eac95917a4708。
- 未计通过：app 静态契约 10 tests OK 仅静态补充；合成/变异自检不计；本轮无真实通过或失败。
- 汇总：real-run/README.md；交接：handoffs/tester-to-lead.txt（≤100字）。
- 未改 harness/、requirements/、first-output/、根首判、模板、meterials；未读 .runtime/X/Y/其他 DSH/密钥；未启停服务、未再运行真实 HTTP。
- 交接：真实执行因环境不就绪阻塞；待隔离实例（Core/DB/下游与 Java/Maven/Docker、令牌、页面）就绪后复测。

## 第四轮（2026-12-22 16:10 后）：定稿措辞修正

- 仅改 real-cases.csv 前置条件 3 处：INT22-05、INT22-06、INT22-09 的“隔离实例green”→“隔离实例就绪”（与 INT22-19 一致）。
- 校验：由 draft 重建旧版哈希=ff3f808fab72936ede7d98d996ecab67ef508f70e7a7d0bbf8b9f6dd3852101f，逐格 diff 仅上述 3 个“前置条件”单元格；26 行、14 列、阻塞 25、未执行 1、通过 0、失败 0、去重ID 26 个唯一；文件无 green。
- 新 SHA-256：ab98e4b20e7f0bf3d4746b43d1bc687abf01f92ec6c9f64494832eede2c6c44d
- draft（0accc8f4…）、first-output 首判（d50be342…）未变；未改 harness/requirements。
- 交接：定稿措辞复核通过，待 lead 后续安排。
