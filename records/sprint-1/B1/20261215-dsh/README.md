# Sprint 1 后端补齐：实现后独立审计与模块回归

> 后续记录：PR #10 审查后另行修订并启动了新的 DSH 四角色会话，见 [`../20261215-pr-followup/dsh/REPORT.md`](../20261215-pr-followup/dsh/REPORT.md)。本目录第一次 DSH 会话和导出保持原样，没有被续写或删除。

> 主协调人补记：本文件由本次 DSH 项目经理生成并保留原文。文中 requirements 对旧 `20261214-completion` 目录“DSH 四角色真实会话缺失”的描述，是审计开始前的历史状态；本次任务本身已产生真实的项目经理主会话和三个子会话。实际会话 ID、可见 Markdown 导出和人工核对见文末“会话归档与人工核对补充”。

任务 ID：B1-DSH-20261215。日期：2026-12-15。基线：当前本地未提交改动（相对 `946f90e`；10 个已修改文件 + `SimulationController.java`、4 个新增测试、`docs/backend-sprint1.md`）。本任务不重做实现，不修改源码/测试/docs/配置/其他记录，不提交或推送，不读取或输出密钥、密码、令牌。

## 结论

- **静态审计**：developer 未发现阻断性缺陷或已确认的越权、漏校验问题；requirements 确认角色分配/登录、租户边界、运行接口、参数、超时和错误处理均有对应实现与证据，但存在 G0 与独立验证缺口。
- **独立回归**：tester 复跑既有测试全部通过——focused 控制器 6/6；application 四类 12/12（Controller 6、Validator 3、RoleAssignment 2、JWT 1），退出码均为 0，无功能失败。
- **环境提示**：`run-focused.sh` 原样运行时输出首部出现本机 `GIT_CONFIG_KEY_0` 配置错误（脚本仍执行并退出 0）；清除该环境变量后同义重跑无报错、结果一致。仅记录为环境问题，不计功能失败。
- **未改变实现与测试**：审计前后 `git status` 与 `git diff --stat` 一致；仅本目录新增记录。

## runner 适用性说明

`agent-team/evidence_runner.py` 的绿色门槛要求先经 requirements → red → confirm-red，且 red 必须在冻结测试上失败；green 还校验测试指纹。本次是已有通过实现上的复验，制造 red 需要改测试或移走实现，均为任务禁止事项，因此 **runner 不适合本次复验，未调用其 init/red/green/deliver/finalize，也未生成 state.json 或伪造红绿状态**。按基线回归处理，原始命令输出由 tester 保存如下。

## 验收映射摘要（详见 handoff/requirements.md）

| # | 验收点 | 状态 | 主要依据 |
|---|---|---|---|
| 1 | 角色分配（仅本租户管理员） | 部分（候选矩阵待 G0） | UserController、UserDataValidator、UserServiceImpl；UserRoleAssignmentTest、SimulationEngineerValidatorTest；作者 `provision.txt` |
| 2 | 登录与令牌 | 模块验证通过；真实登录链路待独立验证 | Authority、AuthController；SimulationJwtTest；作者 `provision.txt`/`http-live.txt` |
| 3 | 租户边界与伪造字段 | 已实现 | SimulationController 鉴权、UserDataValidator；SimulationControllerTest；作者跨租户记录 |
| 4 | 运行接口与公开结果投影 | 模块验证通过；真实 S1 待独立验证 | SimulationController、SimulationClient；SimulationControllerTest；作者 `http-live.txt`/`http-recovery.txt` |
| 5 | 参数校验 | 已实现 | SimulationController；SimulationControllerTest；作者非法输入实测（负载倍率属 Sprint 2） |
| 6 | 超时 | 请求超时已验证；连接超时无直接样例 | SimulationController、SimulationClient；SimulationControllerTest；作者 `http-downstream.txt` |
| 7 | 错误处理与脱敏 | 部分（错误体统一待 G0） | SimulationController、SimulationClient；SimulationControllerTest；作者 `http-downstream.txt` |
| 8 | 既有角色兼容回归 | 模块 JWT/校验通过；真实链路待独立验证 | SimulationJwtTest、SimulationEngineerValidatorTest；作者登录记录 |

## 独立复跑证据（tester/）

| 命令（cwd 均为仓库根，除注明外） | 退出码 | 结果 | 原始文件 |
|---|---:|---|---|
| `bash records/sprint-1/B1/20261214-local/run-focused.sh` | 0 | SimulationControllerTest 6/6 | `tester/run-focused-asis.txt` |
| `GIT_CONFIG_COUNT=0 bash ../../20261214-local/run-focused.sh`（cwd 为 `tester/`；仅清环境变量后同义重跑） | 0 | SimulationControllerTest 6/6 | `tester/run-focused-git-env-fixed.txt` |
| `mvn -B -ntp -f app/deliverable/core/src/application/pom.xml -Dtest=SimulationControllerTest,SimulationJwtTest,UserRoleAssignmentTest,SimulationEngineerValidatorTest -Dsurefire.failIfNoSpecifiedTests=false test` | 0 | 12/12 通过，0 失败/错误/跳过 | `tester/application-four-tests.txt` |

命令、cwd、退出码、耗时另见各同名 `.meta.txt`；tester 汇总见 `tester/REPORT.md`。

## 真实会话交接

本次由项目经理主会话实际创建并收回三个子 Agent：requirements（requirements-analyst）、developer（developer）、tester（test-engineer）。最终交接正文归档于 `handoff/requirements.md`、`handoff/developer.md`、`handoff/tester.md`，原始测试输出在 `tester/`。

## 仍缺的 G0 与独立验证事项

- **G0**：最终权限矩阵（系统管理员能否创建工程师，管理员能否运行/查询历史）与错误响应体统一封装未确认；`docs/requirements.md` 仍为待确认占位，无正式验收编号。
- **独立验证**：真实账号登录/分配、真实 S1 数值与故障链路本轮仅核对同学 2 的 `20261214-completion` 记录，未独立复跑；同学 4 系统测试、同学 5 部署/安全复现、既有管理员回归、页面接入尚未完成；作者记录中的 DSH 四角色真实会话缺失。
- **模块测试覆盖缺口**：TENANT_ADMIN 成功创建工程师路径、`UserServiceImpl` 实际调用链、HTTP 层 401/403 响应体结构、既有工程师更新路径、连接超时分支、503 中断分支无直接独立样例。
- **非阻断风险**：运行接口无专属响应字节上限（沿用全局 16 MiB 入站限制）；重复 JSON 键未拒绝；webconsole 仅放行工程师会话，路由/菜单未接入（页面集成后续工作）。
- 实现、测试、说明及历史证据仍未提交或推送；本目录仅新增审计与回归记录。

## 会话归档与人工核对补充

DSH 版本 0.2.2-rc.5，Web 服务仅监听 `127.0.0.1:3080`，使用已授权的 DeepSeek 模型。项目经理主会话在用完验收后正常停止，其持久化日志与三个子会话均由 `export_sessions.py` 解密、脱敏并导出。

| 角色 | Agent 预设 | 会话 ID | 可见正文、调用与结果 | 最终交接 |
|---|---|---|---|---:|
| 项目经理（主会话） | `project-manager` | `session-9f7ef287-5d8a-4955-b7df-569872bd36d0` | [project-manager.md](sessions/project-manager.md) | [README.md](README.md) |
| 需求分析师 | `requirements-analyst` | `b7555ec7-6b75-4c54-a1f1-38a8022b409d` | [requirements.md](sessions/requirements.md) | [requirements.md](handoff/requirements.md) |
| 开发工程师 | `developer` | `44ff35b1-703d-42fd-9e4d-b77091dbc0c7` | [developer.md](sessions/developer.md) | [developer.md](handoff/developer.md) |
| 测试工程师 | `test-engineer` | `beed5363-9b18-4b2a-80f5-eb630eed6e9b` | [tester.md](sessions/tester.md) | [tester.md](handoff/tester.md) |

三个子会话的 `parentSession` 都是主会话 ID；建立关系、标签、模型和原始会话文件 SHA-256 见 [sessions/index.json](sessions/index.json)。导出文件共记录主会话 63 项、需求 48 项、开发 173 项、测试 25 项可见事件；每个工具的调用与实际结果成对保留。导出仅包含用户/父 Agent 输入、助手可见正文、工具调用参数和工具实际结果，明确排除模型内部 reasoning、传输握手、轮询与用量事件。原始 `.runtime` 会话不在 Git 中，也不应直接提交。

人工检查结论：

- 主会话实际调用子 Agent 工具创建了 `requirements`、`developer`、`tester`，三者分别收到独立任务并返回最终交接，不是由一个 Agent 扮演四角。
- tester 的两次 focused 运行和完整 application 定向运行退出码均为 0，原始输出与 report 一致；首次 GIT 环境警告作为环境问题单列，未计作功能失败。
- developer 未修改代码且未发现阻断缺陷；它列出的成功路径、真实服务、HTTP 错误体等未复跑项属于本次只读审计范围。对应真实账号、真实 S1、故障注入与恢复的原始结果已在 `../20261214-completion/` 保存，本 DSH 任务没有重复执行这些需要外部进程的测试。
- requirements 的“待独立验证”指本次 DSH 审计角色仅核对已有记录，尚未由同学 4/5 独立复验；不代表角色链没有验证。G0 权限矩阵和错误响应体仍待组长确认。
- DSH 本次实际审计、独立模块回归和会话导出已补齐；旧 `20261214-completion/README.md` 中“DSH 缺失”的历史结论现已由本节解决。
