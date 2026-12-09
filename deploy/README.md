# SConnect本地Docker环境

本目录用于课程开发和启动验证。Java25、Maven、Node22和pnpm11.16.0在Docker中运行，本机继续使用其他项目的JDK21。当前启动核心后端、Vue控制台和原版基础服务；没有启动独立协议网关、边缘端或验证高可用。

## 同学首次使用

准备Git、Docker Desktop（Linux容器）、Python3.10+、PowerShell7（pwsh）。不要求本机装JDK25/Maven。Docker当前实测分配约15GB内存；Kafka三节点和Cassandra占用较大，先保证Docker资源充足。

以下命令均在仓库根目录执行，一步成功后再进行下一步。首次依赖下载和编译可能较久，不保证固定完成时间。

### 1. 生成本机配置

```powershell
pwsh -File deploy/environment.ps1 prepare
```

需要代理时，例如本机Clash端口7897：

```powershell
pwsh -File deploy/environment.ps1 prepare -ProxyUrl http://127.0.0.1:7897
```

这会生成被Git忽略的app/script/xaccount、deploy/.local/core.env及maven-settings.xml。已有账号和core.env保留，不自动覆盖；密码随机生成，不写到终端。Linux读取的环境文件使用LF。

HTTP代理从容器访问时转换为host.docker.internal，宿主仍用127.0.0.1。Docker Desktop的镜像/容器代理也需按本机配置；镜像拉取认证可能还需要本次命令的-ProxyUrl。代理地址不写入共享Compose。

### 2. 构建工具镜像、安装前端依赖

```powershell
pwsh -File deploy/environment.ps1 image
pwsh -File deploy/environment.ps1 dependencies
```

镜像拉取需要临时代理可在image命令加-ProxyUrl。前端按当前锁文件使用--frozen-lockfile；禁止默认全局升级依赖或关闭校验。当前锁文件是首次启动修复后的版本，无新增包版本，清理了旧的未使用条目和校验信息。

### 3. 同步源码到Linux卷并构建后端

```powershell
pwsh -File deploy/environment.ps1 sync
pwsh -File deploy/environment.ps1 build
```

构建使用deploy_backend-source，避免Windows挂载路径大量小文件I/O。构建顺序为common/util及依赖→connectivity/netty-mqtt→DAO主依赖与测试辅助jar→核心工程；WinSW来自Jenkins公开仓库并注册到本项目Maven缓存。

构建不执行测试，编译成功不能写成测试通过。DAO测试代码需编译以生成真实tests jar。只构建core相关模块，不等于五模块全部构建。

构建结束时repair-widget-images.mjs仅在Linux卷中修复无法解码的IMAGE资源，使用有效占位PNG，保存原文件备份并输出修改清单。已发现dashboards.json一处；不修改meterials或app中的初始化JSON。其余预览警告仍可能存在。

### 4. 启动基础服务并首次初始化

```powershell
pwsh -File deploy/environment.ps1 infra
pwsh -File deploy/environment.ps1 initialize
```

infra调用原版xinfra.ps1，不删除已有卷。initialize会检查数据库public schema是否为空；非空即拒绝，不自动重置。安装失败后保留日志和数据库现场，不直接重复执行。

如果首次安装失败，需要保留现场并使用新数据库：在人工确认后调整本地core.env的SPRING_DATASOURCE_URL与INFRA_PG_DB，选择新的CACHE_KEY_PREFIX；再运行infra -Database 新库名创建空库，initialize读取core.env指向的数据库。不要把创建新库误当作已有数据迁移。事件数据库、Cassandra仍复用专用基础设施，不能称为完全隔离的第二套平台。

### 5. 启动与检查

```powershell
pwsh -File deploy/environment.ps1 up
pwsh -File deploy/environment.ps1 check
```

- 控制台：http://127.0.0.1:28100
- 核心API：http://127.0.0.1:28280
- 初始化接口：/api/noauth/setup/state
- ACCOUNT_REQUIRED：在页面创建自己的管理员账号；READY：可登录。

首次前端预热可能较慢；check超时可先看日志，不要反复重建。首次启动验证已确认前后端接口HTTP200，当前用户也已进入首页；完整功能回归尚未完成。

## 已有环境日常使用

Docker重启后，先infra，再up和check；不要再次initialize。

```powershell
pwsh -File deploy/environment.ps1 infra
pwsh -File deploy/environment.ps1 up
pwsh -File deploy/environment.ps1 check
pwsh -File deploy/environment.ps1 stop
```

stop只停止core/console，保留数据库服务和全部卷。停止基础服务可用原版xinfra.ps1 down，不用reset或down -v。

后端源码当前是内部卷的工作副本，不会随app自动热更新。源码改动后先stop，再sync/build/up。sync为覆盖复制，会保留已删除的旧源文件；发生源码删除、重命名或版本切换时，应建立新构建卷并重新构建，不能把旧卷结果当作干净构建。

## 配置与数据边界

|文件/目录|作用|提交Git|
|---|---|---|
|Dockerfile.build、compose.*.yml|构建、安装器和运行入口|是|
|prepare.py、environment.ps1、build-backend.sh|本地配置和分阶段命令|是|
|repair-widget-images.mjs|启动数据图片修复，有备份|是|
|.local/、app/script/xaccount|本机密码、代理与环境|否|
|Docker卷|源码构建副本、缓存、数据库|否|

现有Compose项目名deploy与基础设施sconnect，网络sconnect_net，端口28100/28280及2825x。每台电脑只运行一套；如要多实例，应同时参数化项目名、卷、网络、数据库和端口，当前脚本不提供这种隔离。

## 验证状态与已知限制

当前这台机器的核心构建、初始化、前后端状态接口和管理员首页已验证。共享脚本复用了验证过的构建步骤；同学全新克隆、无缓存的完整流程尚待第二台机器验收，不能称为已完成跨机复现。

基础镜像固定到已验证摘要，pnpm固定版本。本机JDK与全局Maven配置不变。配置不上传秘密；初始化数据修复、失败日志与过程度量需在正式报告中如实说明。

## 配置维护检查

```powershell
python -B -m unittest discover -s deploy/tests -v
```

CI自动执行配置生成器测试和Shell语法检查，不下载镜像、不执行全平台部署；绿色CI不代表冷启动复现或产品测试全部通过。
