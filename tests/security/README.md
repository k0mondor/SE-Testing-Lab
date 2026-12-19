# E2 归档与凭据检查

本目录按[测试规范](../../docs/testing.md)记录用例和结果，见[本轮报告](../../records/sprint-2/E2/20261216-evidence/report.md)。

在仓库根目录使用 Python 3.10 以上版本和 Git。测试仅在本机运行，临时仓库使用合成内容，无需真实账号、Docker 或外部模型。

```shell
python -B -m unittest discover -s tests/security -v
python -B -m unittest discover -s records/tests -v
python -B tests/security/check_evidence.py
```

## 结果判读

前两条是单元与异常流程测试。最后一条单独检查 Git 快照，返回 0 表示本次规则未命中，1 表示有待核对项，2 表示检查没有完成。即使前两条通过，也应检查最后一条的输出。工具不会自动替换内容或修改提交。

- 记录输出的 HEAD 提交号。扫描范围为该提交的 `deploy/`、`.github/workflows/`、`records/` 及 `tests/nonfunctional-plan.md`。同时检查是否误跟踪指定本地文件或原始记录。无需展开稀疏检出的全部文件。
- 忽略规则取自当前工作目录。六个样例路径覆盖本地环境、账号、Maven 设置、命令原始输出和 DSH 运行目录。不要把真实账号文件加入 Git 以试验规则。
- 盘点文本中的私钥头、常见服务令牌格式、JWT、Bearer、URL 内嵌凭据和部分直接赋值。规则输出相对位置与类别。无法按 UTF-8 文本读取的材料另行核对。
- 在原提交逐项核实，记录位置、类别、用途与处置状态，避免在报告中粘贴命中原文。若确认存在真实凭据，应暂停分发该材料，通知负责人处置，并在更新后重新检查。历史版本、未提交内容、二进制内部、拆分值及所有自定义格式无法由这组规则完整覆盖。
- 脚本只检测已有导出材料。原始命令、参数、两路输出及失败信息仍须留在受控目录。分享前另存脱敏副本并逐份检查。

## 异常复验

`test_export_failures.py` 用临时文件模拟交付阶段，在原始记录中检查超时、非零退出、已刷新的两路输出、无效清单和导出缺失。它调用仓库现有的 `deliver` 入口，不修改真实 DSH 会话。超时用例最长等待 5 秒后由采集脚本终止子进程。测试使用模拟令牌验证遗漏脱敏时能提示复核。

## 运行态安全与接口核查（SEC-01 / SEC-02 镜像清单 / SEC-03）

在本地 Docker 全栈启动后，通过环境变量传入测试用仿真工程师账号运行 `check_runtime_security.py`：

```powershell
$env:SC_SIM_USER = "<simulation-engineer-email>"
$env:SC_SIM_PASS = "<password>"
python -B tests/security/check_runtime_security.py --base-url http://127.0.0.1:28280
```

脚本依次核对：
- **SEC-01**：`simulation` 无宿主端口映射且位于 `sconnect_net`；其余基础设施与 `core`/`console` 均绑定 `127.0.0.1`；`core` 容器内访问 `http://simulation:8080/health` 返回 200。
- **SEC-02 镜像依赖**：在 `simulation` 容器内执行 `pip check` 与依赖清单盘点，记录镜像标识与运行用户。
- **SEC-03**：对 `/api/simulation/run` 与 `/api/simulation/history` 执行匿名、413 超限、415 媒体类型、404 未知算例、越界/错类型/伪造字段/重复键/路径穿越及非法分页与 UUID 检查，验证无异常栈、SQL、内部地址或路径泄漏，且入口拒绝不新增历史记录。
