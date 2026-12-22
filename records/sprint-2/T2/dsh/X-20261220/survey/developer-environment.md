# X 线开发环境只读调查与最小测试材料方案

- 任务：S2-4号-X-20261220；角色：developer；时间：2026-12-20 23:02–23:06（Asia/Shanghai）。
- DSH_SESSION_ID：`6c22f859-e64b-498f-b9f2-676fc774b3bd`
- 工作目录：仓库根；分支 `test/26-functional-sprint2`；实际 HEAD `55932a94a6ad3f0852689353af19301a8d302fb5`。
- 只读边界：未读 `X-20261220-superseded-missing-preset/`、`agent-team/.runtime/`、`.env`、密钥或凭据文件；未改 `meterials`、未改全局 Git 配置、未运行正式契约套件、未登录、未启停/重建容器、未写业务数据。
- 原始输出：本目录 `raw/`（命令 stdout/stderr 与 HTTP 响应原文）。

## 1. Python 静态测试入口（api / parity / ui contract）

| 检查 | 结果 | 证据 |
| --- | --- | --- |
| 入口文件 | 原版与候选均有 `script/test/test_{api_contract,parity,ui_contract}.py`、`run.sh`、`script/check/endpoints.py`、基线清单；三套测试文件两侧字节相同（sha256 前 16 位 `ce966508a95b6e4a` / `3539a57d248ad282` / `7665b2bed1c6f734`） | `raw/static-entry-tree.txt`、`raw/static-entry-integrity.txt` |
| 测试相关文件是否被改 | 仅 `app/script/test/run.sh` 有既有改动；三套测试、`endpoints.py`、`meterials/code` 相对 HEAD 无改动 | `raw/static-entry-integrity.txt`、`raw/git-state.txt` |
| 原版只读与锚点 | `meterials/code` 无未跟踪文件、无 `__pycache__`；`git diff <锚点6571b22> -- meterials/code` 为空（内容与锁定基线一致） | `raw/static-entry-tree.txt`、`raw/git-state.txt` |
| 发现/导入检查（不执行测试体） | cwd=各源码根、`python3 -B`：API 10、PARITY 7、UI 6（共 23），import_errors=0，退出码 0 | `raw/static-entry-discovery.txt` |

**Git 注入异常**：环境含 `GIT_CONFIG_COUNT` 与 `GIT_CONFIG_VALUE_*`，但缺 `GIT_CONFIG_KEY_*`。直接 `git rev-parse HEAD` 退出 128（`error: missing config key GIT_CONFIG_KEY_0`）；`env -u GIT_CONFIG_COUNT git rev-parse HEAD` 退出 0 并输出上述 HEAD。所有 git 命令、以及入口内部的 `git rev-parse HEAD` 都需清该变量。

**留给 tester 的留证命令**（本轮未运行）：

```sh
# 从仓库根；输出目录必须全新且不在 meterials 内（内部会 git rev-parse HEAD，必须清注入）
env -u GIT_CONFIG_COUNT python3 -B tests/baseline/run_offline.py --source meterials/code --output <全新输出目录>
env -u GIT_CONFIG_COUNT python3 -B tests/baseline/run_offline.py --source app --output <全新输出目录>

# 单套复核（cwd = meterials/code 或 app；不依赖 git）
python3 -B -m unittest discover -s script/test -p test_api_contract.py -v
python3 -B -m unittest discover -s script/test -p test_parity.py -v
python3 -B -m unittest discover -s script/test -p test_ui_contract.py -v
```

- `run_offline.py` 以 `cwd=<source>` 运行三套，各自保存 stdout/stderr/退出码并写 `results.json`；目录已存在即拒绝；三套全“通过”才退出 0。它不写源码/`meterials`。
- 三套测试只读源码与基线文件：无网络、无子进程、无默认写入；唯一写入口是 `test_parity.py --write-baseline`（显式参数，留证禁用）。`-B` 阻止字节码写入。
- 不要用 `<source>/script/test/run.sh` 跑原版：其 `python3` 未带 `-B`，会在 `meterials/code` 写 `__pycache__`；`all`/`java` 还依赖 Maven 与 Playwright；`ui` 缺 Playwright 时输出 skipped 仍退出 0，不能作通过证据。
- `run_offline.py` 的“阻塞/未执行/失败”是既有基线口径，不等于 requirements 第 2 节四结论；本线入口自检需新模块 `x_entry_gate.py`。

## 2. 本机运行时与服务只读探测

| 项 | 结论 | 退出码 / 原始输出 |
| --- | --- | --- |
| Python | 3.14.6，`unittest` 可用（`/Library/Frameworks/Python.framework/Versions/3.14/bin/python3`） | 0；`raw/runtime-versions.txt` |
| Node / npm / pnpm | v24.23.0 / 11.19.0 / 11.25.0（Node 由 PATH 指向运行时目录，未读其内容） | 0；`raw/runtime-versions.txt` |
| Java | 不可用：`/usr/bin/java` 仅占位，`java -version` 报 “Unable to locate a Java Runtime”；`JAVA_HOME` 未设置；`/Library/Java/JavaVirtualMachines` 为空 | 非 0；`raw/runtime-versions.txt`、`raw/runtime-java-maven.txt` |
| Maven | 不可用：`mvn` 未找到，`~/.m2` 不存在 → `run.sh java/all` 不可跑 | —；`raw/runtime-java-maven.txt` |
| Playwright | 未安装：`app/deliverable/webconsole/src/node_modules/@playwright/test` 不存在，无 `app/package.json` → 浏览器测试不可用 | —；`raw/runtime-java-maven.txt` |
| 其它工具 | curl 8.7.1、Git 2.54.0、Docker 29.8.0、Docker Compose v5.5.1 可用 | `raw/runtime-versions.txt`、`raw/docker-ps.txt` |

**仅名称检查环境变量**：共 79 个变量名；凭据/账号/设备类关键词仅命中 `USER`；无令牌、密码、设备、租户或 SConnect/ThingsBoard 专用账号变量。`deploy/README.md` 所述本机凭据位于 `.local/`、`app/script/xaccount`，本轮未读取。因此登录正例、设备上报、规则触发、展示均无凭据可用，记阻塞（证据不足）；不猜密码、不登录。

### 端口与版本（无凭据、未登录）

| 端点 | 可达性 | 无登录可确认的信息 | 原始输出 |
| --- | --- | --- | --- |
| core `127.0.0.1:28280` | TCP 可达；有容器映射 | `GET /api/noauth/setup/state` → 200 `{"status":"READY"}`；`GET /actuator/info`（无需登录）→ 200：build.version `4.4.2-SNAPSHOT`、artifact `application`、group `com.sconnect`、name `SConnect Server Application`，git branch `test/26-functional-sprint2`、commit `2099565`、build time 2026-12-20T12:52:07Z；`GET /api/system/info` → 401 `Authentication failed`（未尝试登录）；`/api/noauth/system/development` → 200 `false`；根路径 404 JSON | `raw/http/core-*`、`raw/tcp-probe.txt` |
| console `127.0.0.1:28100` | TCP 可达；有容器映射 | 根路径 200 `text/html`，Vite 开发页（`/@vite/client`），标题 `SConnect`；`/package.json` → 200，version `4.4.0`；`/api/noauth/setup/state` 经代理 → 200 `READY`；`/api/system/info` 经代理 → 401。无登录仅能确认包版本 4.4.0，未见仓库 SHA/构建号（开发服务器，非发布构建标识） | `raw/http/console-*`、`raw/tcp-probe.txt` |
| HTTP transport `127.0.0.1:28081` | 不可达：`nc` 退出 1，`curl` 退出 7（Couldn't connect） | 无；`docker ps` 中无容器发布 2808x 端口（仅 core 28280、console 28100、基础设施 2825x，仿真服务未映射宿主端口） | `raw/tcp-probe.txt`、`raw/http/transport-root.*`、`raw/docker-ps.txt` |

**版本核对**：部署 core 自报 commit `2099565` 是当前 HEAD `55932a9` 的祖先（落后 2 个提交 `9ee405b`、`55932a9`）；`git diff 2099565 HEAD -- app/deliverable/core` 为空，即 core 源码一致。console 为 Vite 开发服务器（仅 `package.json` 4.4.0），transport 不可用，原版隔离实例未探测/未确认。真实用例的版本/SHA 门槛、无凭据与 transport 缺失应一并交 tester 判定阻塞（`raw/core-version-vs-head.txt`）。

**环境结论**：只有 Python 静态三套件可运行；登录正例、设备上报、规则、展示均阻塞；运行时证据只能记“证据不足”，不得计通过。

## 3. 最小测试材料方案（本轮只定方案，不实现）

- 模块路径：`records/sprint-2/T2/dsh/X-20261220/harness/x_entry_gate.py`（尚未创建；纯标准库、无文件/网络/子进程/环境访问）。
- 接口（固定）：`classify_run(exit_code, stdout="", stderr="", *, required_keys=(), key_results=None, blocked=False, error=None) -> dict`，返回 `{"status": ..., "reasons": [...]}`；`status` ∈ {`通过`, `失败`, `无效`, `证据不足`}；`reasons` 为非空、确定性顺序的中文原因列表，命中多条时保留失败迹象（如阻塞与失败并存）。
- 判定顺序（requirements 第 2 节，命中即止）：
  1. **无效**：执行器异常（`error` 非空；`exit_code is None` 按执行器/退出码缺失处理）、摘要缺失/不完整、零发现、零执行、全跳过、关键断言总数 0（`required_keys` 为空）任一。
  2. `blocked=True` → **证据不足**（即使同时有关键断言 FAIL，失败只进 reasons）。
  3. 有执行且无阻塞，出现失败信号（任一必需关键断言 FAIL、失败数 > 0、错误数 > 0、`exit_code != 0`）→ **失败**（与关键断言跳过并存时仍判失败）。
  4. 否则，存在跳过（`skipped > 0`）、必需关键断言 SKIP、或必需关键断言在 `key_results` 中缺项 → **证据不足**。
  5. 否则 **通过**：正数发现/执行、无跳过、必需关键断言全部执行且 PASS、失败/错误为 0、摘要完整、退出码 0、无阻塞。
- 摘要解析方案（具体字面格式由 tester 红测钉定）：合并 stdout+stderr，识别 unittest 风格摘要——恰一条 `Ran N tests in ...` 与一条终态 `OK` / `OK (skipped=N)` / `FAILED (...)`；`discovered` 取 `Ran`，`skipped`/`failures`/`errors` 取终态括号（缺省 0），`executed = discovered - skipped`；缺失、重复或不完整 → 无效。`key_total = len(required_keys)`；`key_results` 为 `{键: PASS|FAIL|SKIP}`（大小写不敏感）；必需键缺失或未知状态 → 证据不足，非必需键忽略。
- 预期自检映射：X-01（发现 4、跳过 4、退出 0）→ 无效；X-03（发现 0、关键断言 0、退出 0）→ 无效；X-02（登录 PASS、设备上报 SKIP、退出 0）→ 证据不足；X-04（发现 5、执行 5、5 项关键断言 PASS、退出 0）→ 通过；关键断言 FAIL（有执行、无阻塞）→ 失败；阻塞+失败 → 证据不足；关键断言跳过+非零退出 → 失败；零执行+非零退出 → 无效。
- TDD 流程：tester 按 requirements 第 2 节与 X-R-07/08 写红测（建议 `harness/test_x_entry_gate.py`，路径由 tester/lead 定）；lead confirm-red 后我只最小实现该模块，不改测试、不降验收；绿后交 tester 留证。本文件不是实现，`harness/` 目录本轮未创建。

## 原始输出清单（`survey/raw/`）

- `runtime-versions.txt`、`runtime-java-maven.txt`、`env-names.txt`
- `git-state.txt`、`core-version-vs-head.txt`、`docker-ps.txt`、`tcp-probe.txt`
- `static-entry-tree.txt`、`static-entry-integrity.txt`、`static-entry-discovery.txt`、`static-tests-side-effects.txt`
- `http/`：core/console/transport 各探测的 `*.headers.txt`、`*.body.txt`、`*.result.txt`、`*.err.txt`

注：`survey/raw/` 被 `.gitignore:25`（`records/**/raw/`）忽略，原始输出只保留在本机工作区，不随 Git 提交。
