# 四角色开发团队：同学安装与使用指南

本目录使用DeepSeek Harness（DSH）配置项目经理、需求分析师、开发工程师、测试工程师四种角色。每位同学在自己的电脑安装运行，同步本目录配置即可。不要复制别人的.runtime目录或API密钥。

## 1. 准备环境

当前操作指南面向Windows PowerShell，已在本机Windows环境验证；其他系统尚未验证。

- 安装Git、Node.js及npm，确保终端能运行git、node、npm。
- 安装Python 3.10或更新版本，确保python命令可用。流程证据脚本使用Python标准库。
- 准备老师提供的DeepSeek API密钥和允许使用的模型。
- Maven、JDK、pnpm等是SConnect任务所需环境，DSH安装不会自动安装它们。

首次检查：

```powershell
git --version
node --version
npm --version
python --version
```

克隆仓库并进入根目录（已克隆的同学直接进入自己的目录）：

```powershell
git clone https://github.com/k0mondor/SE-Testing-Lab.git
cd SE-Testing-Lab
```

## 2. 首次安装

在仓库根目录执行：

```powershell
powershell -ExecutionPolicy Bypass -File agent-team/install.ps1
```

安装脚本会下载Node 24.23.0和DSH 0.2.2-rc.5，放入agent-team/.runtime，不替换系统Node。首次安装依赖较多，可能需要较长时间。安装阶段可能提示系统Node版本低于DSH要求；最终运行使用独立Node24，仍需确认安装命令成功结束。安装出错保留错误信息，不要自行改版本。

只需首次安装；之后拉取配置更新通常无需重装。需要升级工具时由小组统一变更版本并复验。

## 3. 启动本地界面

```powershell
powershell -ExecutionPolicy Bypass -File agent-team/start.ps1
```

保持终端运行，复制终端输出的完整本地URL到浏览器。URL可能包含访问令牌；仅打开http://127.0.0.1:3080可能返回401，不要把带令牌地址公开分享。脚本不会自动打开浏览器。

若3080已被占用，先检查是否已有DSH在运行，避免重复启动；也可以换端口：

```powershell
powershell -ExecutionPolicy Bypass -File agent-team/start.ps1 -Port 3081
```

停止服务在启动终端按Ctrl+C。配置变化后新建会话验证；已有会话和子Agent可能继续使用创建时的角色配置。

## 4. 配置DeepSeek和工作区

1. 打开Settings → Models，在DeepSeek提供商卡片填写密钥并保存。
2. 从实际可用模型列表选择老师允许的4.1模型，不自行猜写模型ID。
3. Choose workspace选择自己电脑上的SE-Testing-Lab仓库根目录。
4. 新建会话，选择“项目经理”预设。
5. 在模型/推理设置菜单检查Use Agent Teams已开启；配置对新主会话默认开启。

密钥、会话等运行数据保存在agent-team/.runtime/home中，Git忽略整个.runtime。不要截图或提交密钥、凭据文件及本地访问令牌。

## 5. 给团队提交任务

新建自己的开发分支，任务指定唯一ID、范围和证据目录。不同同学使用独立克隆或worktree；同一个团队的子Agent共享目录，写测试和修改实现应顺序执行。

可复制下面模板，替换尖括号内容：

```text
任务ID：<唯一任务ID>
目标：<具体功能或验证目标>
验收条件：<可观察的输入输出、边界与异常>
允许修改：<实现目录、测试目录、records下本任务目录>
测试命令：<实际命令与工作目录；未知时先调查>

请使用项目经理主会话，并创建三个子Agent，明确指定：
requirements / agent_preset=requirements-analyst
 developer / agent_preset=developer
 tester / agent_preset=test-engineer

先读取agent-team/evidence_runner.py。
开发任务按需求→红测试→确认失败原因→实现→绿测试推进，
通过runner保存原始输出和阶段记录，修复最多两轮。
调查或基线测试任务如不适用TDD，应如实说明，不制造红测试。
不修改meterials，不提交或推送Git。
需求、交接、总结简洁，原始输出单独保存。
完成前核对三角色产物，deliver后finalize，等待人工审查。
```

子Agent的名称不等于预设；创建时必须指定agent_preset。主Agent负责交接，不能只让一个Agent扮演四个角色并声称已经协作。

## 6. 流程记录与交付检查

runner的命令均通过python agent-team/evidence_runner.py调用，--evidence使用本次记录目录。完整参数可查看：

```powershell
python agent-team/evidence_runner.py --help
```

|动作|用途|
|---|---|
|init|锁定本次工作目录、测试目录、命令及超时；--command必须放最后|
|requirements|记录需求确认原因|
|red / confirm-red|执行预期失败测试，检查失败原因后确认；环境失败不能冒充功能失败|
|green / retry|复测并申请有限修复|
|handoff|记录明确提供的交接正文，不等于完整会话导出|
|deliver|--role为requirements/developer/tester；--file指向JSON数组manifest，内含实际非空产物的绝对路径|
|finalize|验证三角色交付、产物哈希及测试指纹后统一收尾，可重复调用而不重复生成完成事件|
|report / status|生成摘要或查看状态|

完成后人工检查state.json、events.jsonl、report.md、原始stdout/stderr及代码差异。ready-for-human只表示可交人工审查。测试命令成功不代表用例充分，也不代表需求正确。

测试本身有错时先停止，请人批准修订，保留原记录、修改原因和diff；另建运行目录验证。已有实现上的重跑应标为回归或恢复验证，不得移走实现制造红测试后声称是新的TDD开发。

## 7. 当前验证范围

已用小型Python任务验证四角色协作、实际代码与测试执行、runner阶段门槛、两轮修复上限、测试指纹变化拒绝、交付文件存在性与哈希检查、拒绝归档和幂等收尾。本地自动化还验证了命令启动失败、超时和缺角色交付。

尚未完成：SConnect真实任务验证、完整DSH会话自动导出、角色文件写入硬隔离、阻止Agent绕过runner、跨平台验证。项目经理提示中的顺序和输出限制仍需模型遵守；不能把当前工具称为完整强制流水线。

同一会话可以继续历史；同工作区新会话不会自动继承其他会话全部聊天。跨任务交接应提供当前版本、接口、问题与测试记录文件。

## 8. Git共享范围

提交：team.patch.yml、install.ps1、start.ps1、evidence_runner.py和本说明。

忽略：.runtime（依赖、凭据、会话）、sandbox/trial-*、records/trials/trial-*以及旧trial-task.txt。前期试跑文件保留在本机，未删除；正式Sprint的测试用例、阶段报告及必要证据另行组织，不在这些trial目录下。

## 9. 常见问题

- 401：打开启动终端输出的完整带令牌URL。
- EADDRINUSE：已有服务占用端口，不要反复启动；确认原服务或换端口。
- 模型不可用：核对密钥、实际模型列表、账户余额和老师额度，不发送密钥给其他人。
- 找不到四角色：确认使用start.ps1加载team.patch.yml，并新建会话。
- 等待子Agent：查看子Agent状态和工具执行；wait_agent本身可能只是正常等待。
- Git提示GIT_CONFIG_KEY_0缺失：属于环境配置问题，保留报错联系组长，不全局修改Git配置掩盖。

官方资料：[DSH项目](https://github.com/deepseek-ai/deepseek-harness)、[模型配置](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/user/guide/providers.md)。当前说明对应锁定版本，后续升级需要重新核对。

## 省Token默认规则

角色提示与工具已精简。默认只写必要代码测试、runner原始证据和一份简短报告；不生成全仓清单、重复日志或角色长报告。移除默认网页搜索、办公文件、插件管理等非本轮开发必需工具；文件操作、终端、检索、团队协作及上下文压缩保留。省Token效果需要真实任务对比，尚无量化保证。已有会话可能保留旧预设，请新建会话验证。
