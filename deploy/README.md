# SConnect本地Docker环境

本目录用于课程开发和启动验证。Java25、Maven、Node22和pnpm11.16.0在Docker中运行，本机继续使用其他项目的JDK21。当前启动核心后端、Vue控制台和原版基础服务；没有启动独立协议网关、边缘端或验证高可用。

## 同学首次使用

准备 Git、Docker Desktop（Linux 容器）、Python 3.10+、PowerShell 7（pwsh）。不要求本机装 JDK 25 或 Maven。用 `docker info --format '{{.MemTotal}}'` 查看 Docker 引擎可用的总字节数。Kafka 三节点和 Cassandra 占用较大，启动后用 `docker stats --no-stream` 查看各容器用量和上限。

以下命令均在仓库根目录执行，一步成功后再进行下一步。首次依赖下载和编译可能较久，不保证固定完成时间。

### 0. 检查部署环境

```powershell
pwsh -File deploy/environment.ps1 preflight
```

预检输出 Python、PowerShell、Docker Compose 版本、当前 Docker context 和 Linux 引擎版本。确认 context 指向本机测试引擎。复现和非功能测试另外记录 Docker 的 CPU 与内存分配。找不到 Docker 命令时，安装 Docker Desktop 后打开新终端；找得到命令但连不上服务时，先确认 Docker Desktop 已启动。

脚本优先使用 `python`，找不到时使用 Windows 的 `py -3`。如果终端识别到商店别名或选错 Python，可在 `preflight` 和 `prepare` 中显式指定 `-PythonExecutable 'C:\path\to\python.exe'`。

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

> 旧环境升级前先核对[数据保护范围](#数据保护范围)和 [Kafka 日志目录](#kafka-升级与内存排查)。`infra` 会检查已知的旧日志路径，但无法覆盖所有自定义路径或其他项目。

```powershell
pwsh -File deploy/environment.ps1 infra
pwsh -File deploy/environment.ps1 initialize
```

infra调用xinfra.ps1，将本机部署发布的基础设施端口绑定到 `127.0.0.1`，容器内服务仍通过 Docker 网络通信。启动保留已有卷。initialize会检查数据库public schema是否为空；非空即拒绝，不自动重置。安装失败后保留日志和数据库现场，不直接重复执行。

如果首次安装失败，需要保留现场并使用新数据库：在人工确认后调整本地core.env的SPRING_DATASOURCE_URL与INFRA_PG_DB，选择新的CACHE_KEY_PREFIX；再运行infra -Database 新库名创建空库，initialize读取core.env指向的数据库。不要把创建新库误当作已有数据迁移。事件数据库、Cassandra仍复用专用基础设施，不能称为完全隔离的第二套平台。

### 5. 启动与检查

```powershell
pwsh -File deploy/environment.ps1 up
pwsh -File deploy/environment.ps1 check
```

- 控制台 http://127.0.0.1:28100
- Core http://127.0.0.1:28280
- 两个入口都应从 `/api/noauth/setup/state` 返回 HTTP 200 和 JSON。首次安装返回 `ACCOUNT_REQUIRED` 时按页面引导创建管理员，`READY` 表示可以登录。

Compose 在 console 中显式设置 `VITE_GLOB_API_URL=/api`。浏览器向同源的 `/api` 请求，Vite 再转发至 `http://core:28280`。从旧版本升级请运行下方的 `up`，以应用新容器配置。只重启旧容器不会更新环境变量。若登录跳到初始化页，请先在浏览器网络面板检查实际请求路径和 Content-Type。无前缀的 `/noauth/setup/state` 即使返回 200，也可能只是 HTML。

`up` 先启动 core，确认状态后才启动 console，并等待代理返回相同状态。`check` 仅查询，分别打印每个入口的尝试次数、阶段耗时和最后状态。两者均接受 `-ReadyTimeoutSec`，每阶段默认最多等待 300 秒，允许 1 至 900 秒。每次 HTTP 请求最多 6 秒，失败后约 1 秒再试。up 在控制台阶段先请求 /src/main.ts 触发 Vite 编译，再要求代理连续三次与 Core 一致，成功采样间隔约 3 秒，失败则重新预热计数。check 保持单次成功即可。两个阶段分别计时，不包含 Docker 命令执行时间。超时以非零状态退出，不会自动初始化或删除数据。该检查覆盖 API 就绪状态，登录、求解与页面仍须另验。

### 保留数据卷的恢复步骤

1. 记录当前提交和测试账号角色。确认已有环境已完成初始化，并按下文单独启动仿真服务。保存一次成功运行编号和结果。不要记录密码或令牌。
2. 用 `pwsh -File deploy/environment.ps1 stop` 停止 core 与 console。基础服务继续运行。执行 `pwsh -File deploy/environment.ps1 up`，再执行 `pwsh -File deploy/environment.ps1 check`。已建号的环境应从两处读到 `READY`。若出现 `ACCOUNT_REQUIRED`，先检查数据库和卷是否指向原环境，暂停建号。
3. 若超时，用 `docker compose -f deploy/compose.core.yml logs --since 10m --timestamps core console` 在本机查看时间线，分享前先脱敏。Core 未就绪时先检查数据库、依赖及服务日志。若只有代理超时且配置已更新，可单独执行 `docker compose -f deploy/compose.core.yml restart console`，再执行 `pwsh -File deploy/environment.ps1 check -ReadyTimeoutSec 90`。不要运行 `initialize`、`reset` 或 `down -v`。
4. 用原测试账号重新登录，核对菜单与权限，运行两次固定算例，确认编号不同且数值符合容差。对照同时启动时，仅在隔离测试环境停止应用后使用 `docker compose -f deploy/compose.core.yml up -d core console`。记录统一起点、两个地址首次返回有效 JSON 的时间、重试次数和错误。外部网关扩展仓库 TLS 同步错误单列，结合登录与求解结果判断实际影响。

## 已有环境日常使用

旧版 Kafka 首次升级前先检查数据目录。日常重启 Docker 后依次运行 infra、up 和 check，无需再次 initialize。

```powershell
pwsh -File deploy/environment.ps1 infra
pwsh -File deploy/environment.ps1 up
pwsh -File deploy/environment.ps1 check
```

需要暂停 core 和控制台时再运行 `pwsh -File deploy/environment.ps1 stop`。仿真服务和基础服务仍会运行。仅暂停容器时使用 [Compose stop](https://docs.docker.com/reference/cli/docker/compose/stop/)，保留容器和卷。

后端源码当前是内部卷的工作副本，不会随app自动热更新。源码改动后先stop，再sync/build/up。sync为覆盖复制，会保留已删除的旧源文件；发生源码删除、重命名或版本切换时，应建立新构建卷并重新构建，不能把旧卷结果当作干净构建。

### 数据保护范围

操作前先确认 Docker 上下文和目标项目。按[仓库默认配置](../app/script/deploy/deploy.env)，基础设施的 containers 和 dev 环境分别使用 `sconnect`、`sconnect_dev`。旧项目名为 `sconnect-stack`，应用部署项目为 `deploy`。以下命令只列资源，包含已停止的容器。

```powershell
docker context show
foreach ($project in 'sconnect', 'sconnect_dev', 'sconnect-stack', 'deploy') {
    $label = "label=com.docker.compose.project=$project"
    Write-Host $project
    docker ps -a --filter $label --format '{{.Names}} {{.Status}}'
    docker volume ls --filter $label --format '{{.Name}}'
    docker network ls --filter $label --format '{{.Name}}'
}
```

标签只显示归属于该项目的资源。还要核对容器挂载和外部卷。遇到项目名不符、卷用途不清或检查失败时，保留现场，先确认数据归属并验证备份可恢复。

| 入口 | 检查与影响 |
|---|---|
| 普通 `xinfra up` / `down` | 在当前项目检查 kafka-1 至 kafka-3 的容器可写层。发现新增或修改的 `/tmp/kafka-logs/meta.properties`，或容器列表、差异查询失败时中止。检查通过也不能证明其他目录已备份。`down` 会移除容器，默认保留命名卷。 |
| `xinfra reset` | 执行 `down -v --remove-orphans`，删除前不经过上面的旧日志检查。会尝试删除当前基础设施项目的容器、孤立容器和卷，涉及 PostgreSQL、Cassandra、ZooKeeper 和三份 Kafka 卷。后续重新启动或填充演示数据无法恢复旧记录。 |
| 旧项目接管 `-AdoptLegacy` / `--adopt-legacy` | 在当前项目检查之前，按固定标签 `sconnect-stack` 尝试强制移除旧容器并删除旧卷和网络。选择 dev 也不会改变这个目标。该操作不复制数据。需要保留旧数据时，不要使用接管参数。 |
| 直接运行 Docker Compose | 绕过 xinfra 检查。[up](https://docs.docker.com/reference/cli/docker/compose/up/) 可能因镜像或配置变动重建容器，可写层随之丢失。[down](https://docs.docker.com/reference/cli/docker/compose/down/) 默认保留命名卷，附加 `-v` 会请求删除声明的命名卷和附属匿名卷。声明为 external 的卷和网络由外部管理。 |

以上行为对应 [PowerShell 入口](../app/script/xinfra.ps1)、[Bash 入口](../app/script/xinfra.sh)和[基础服务卷配置](../app/script/deploy/infra.yml)。重置、接管或手动删除前，先停写，核对受影响的容器与卷，在目标项目之外保留备份，并在隔离环境检查恢复结果。只备份容器可写层无法覆盖挂载卷中的数据。

### Kafka 升级与内存排查

旧配置挂载了数据卷，但 Kafka 可能把消息和集群元数据写在容器的 `/tmp/kafka-logs`。升级前用以下只读命令检查默认项目的三个节点，已停止的容器也能检查。

```powershell
foreach ($i in 1..3) {
    $node = "sconnect-kafka-$i-1"
    docker inspect -f '{{.Name}} state={{.State.Status}} exit={{.State.ExitCode}} oom={{.State.OOMKilled}}' $node
    docker diff $node | Select-String '/tmp/kafka-logs/meta.properties$'
}
```

若发现旧的 `meta.properties`，先停止写入并停机，保留旧容器，逐节点备份整个日志目录。在核对三个 `cluster.id` 一致、`node.id` 分别为 1、2、3 后，将每份数据连同隐藏文件和权限复制到对应的空卷 `sconnect_kafkadata1` 至 `sconnect_kafkadata3`。目标卷已有文件时先核对来源，不能直接覆盖。迁移前不要执行 `down`、`reset` 或重建容器。PowerShell 和 Bash 的 `xinfra up/down` 检测到旧日志会中止，直接使用 Compose 不具备此保护。确认备份可恢复、逐文件校验完成并保留恢复镜像后，通过 Docker Desktop 仅移除已迁移的三个旧 Kafka 容器，保留卷，再执行 `infra`。

本地配置将日志写入卷挂载点 `/var/lib/kafka/data`。每个容器上限为 1 GiB，Java 堆从 128 MiB 起步，最大 384 MiB，给线程、堆外缓冲区和文件缓存留出空间。若发现退出码 137，结合 `oom=true` 和内核日志判断是否超出内存限制。恢复后检查三个节点是否在运行，并验证副本同步及消息收发。仅检查控制台和核心接口无法判断 Kafka 是否可用。

## 可选的内部仿真服务（E1-c）

先完成本机配置，启动基础设施、core 和控制台。确认 core 已连接 `sconnect_net`。仿真服务沿用该网络，使用容器地址 `http://simulation:8080`，仅镜像内部声明端口。健康检查由镜像提供。

[S1-b 已合入 main](https://github.com/k0mondor/SE-Testing-Lab/pull/12)。使用仓库内 [simulation](../app/deliverable/productservices/simulation/README.md) 目录的 Dockerfile 与锁定依赖，按 [G0 v1](../docs/architecture.md) 验证。以下命令从仓库根执行，需要支持 `--wait` 的 Docker Compose、含 curl 的 core 镜像和 Python 3.10+。前两行清除当前 PowerShell 进程可能残留的候选版本设置。

```powershell
$env:SC_SIMULATION_CONTEXT = $null
$env:SC_SIMULATION_IMAGE = $null
$compose = @('-f', 'deploy/compose.core.yml', '-f', 'deploy/compose.simulation.yml')
docker compose @compose build simulation
if ($LASTEXITCODE) { throw '仿真服务构建失败' }
docker compose @compose up -d --no-build --pull never --no-deps --wait --wait-timeout 100 simulation
if ($LASTEXITCODE) { throw '仿真服务未就绪' }
python -B deploy/check_simulation.py
```

复跑时可直接重复上面的启动与检查命令。标准镜像标签为 `se-testing-lab/simulation:sprint1`。检查脚本先核对容器、网络和端口，再从运行中的 core 容器发出 `GET /health`、固定算例和未知算例请求。预期依次为 200、200、404，且固定算例收敛、节点电压与线路负载率在 [G0 的绝对容差](../docs/requirements.md) 内。失败时返回非零退出码。脚本末尾记录一次 CPU 和内存采样。详见[合并后的复验记录](../records/sprint-1/E1-c/20261215-main/report.md)。

### Java 客户端复核

本地 core 构建卷提供 Jackson 依赖。若已包含 [#10](https://github.com/k0mondor/SE-Testing-Lab/pull/10) 的新版 `SimulationClient.Response`，运行 `pwsh -File deploy/check_client.ps1`。否则可用以下步骤验证候选客户端。

```powershell
git fetch --no-tags https://github.com/k0mondor/SE-Testing-Lab.git refs/pull/10/head
if ($LASTEXITCODE -or (git rev-parse FETCH_HEAD) -ne '2f7cdfe368a1352e9077ada59e75497d8afd0244') { throw '请核对 #10 新版本' }
New-Item -ItemType Directory -Force -Path .tmp/b1-2f7cdfe | Out-Null
git show FETCH_HEAD:app/deliverable/core/src/application/src/main/java/com/sconnect/server/service/simulation/SimulationClient.java | Set-Content -Encoding utf8NoBOM .tmp/b1-2f7cdfe/SimulationClient.java
if ($LASTEXITCODE) { throw '客户端导出失败' }
pwsh -File deploy/check_client.ps1 -ClientSource .tmp/b1-2f7cdfe/SimulationClient.java
```

校验器检查固定算例的 HTTP 200、字段、对象集合及原始精度，未知算例要求 HTTP 404 和 `UNKNOWN_CASE` 同时成立。另用合成响应排除 500 和状态码错配。正式 core 配置为 `simulation.endpoint=http://simulation:8080/simulate`、`simulation.connect-timeout-ms=2000`、`simulation.request-timeout-ms=5000`，均为该客户端所在控制器的默认值。页面通过 core 的 `POST /api/simulation/run` 发起请求，真实账号、角色和页面需要单独验收。查看日志或只停止仿真容器可用下列命令。

```powershell
docker compose @compose logs --tail 50 simulation
docker compose @compose stop simulation
```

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

组长机器上已验证核心构建、初始化、前后端状态接口和管理员首页。同学 5 在 Windows 11 独立克隆中完成了核心部署复现，验证了基础服务、数据库初始化、控制台与 core 联通及管理员登录。首次镜像和依赖下载中遇到的超时、认证及恢复步骤见[独立复现记录](../records/sprint-1/E1-a/20261213-docker/report.md)。

基础镜像固定到已验证摘要，pnpm固定版本。本机JDK与全局Maven配置不变。配置不上传秘密；初始化数据修复、失败日志与过程度量需在正式报告中如实说明。

## 配置维护检查

```powershell
python -B -m unittest discover -s deploy/tests -v
```

CI自动执行配置生成器测试和Shell语法检查，不下载镜像、不执行全平台部署；绿色CI不代表冷启动复现或产品测试全部通过。

## 4.4.2 验收环境（Windows Docker Desktop）

保卷启动时，Windows 绑定目录中的 Vite 模块加载可能阻塞代理。验收使用 Linux 卷。先按上文完成依赖安装和后端准备，再从仓库根目录在同一个 PowerShell 7 会话中执行以下命令。

```powershell
./deploy/prepare-console.ps1
./deploy/environment.ps1 up -ReadyTimeoutSec 300
./deploy/environment.ps1 check
```

脚本将 HEAD 的控制台源码导入新卷，复用当前 Compose 项目的 node_modules 并重建内部工具。保持 Compose 项目名一致。脚本会设置并打印 SC_CONSOLE_VOLUME。新会话使用已有卷时，先设置同名环境变量再执行 up。控制台工作目录为 /console。修改前端源码后需先提交、更新依赖并重建快照。回到开发模式时在当前会话执行 `Remove-Item Env:SC_CONSOLE_VOLUME -ErrorAction SilentlyContinue` 再执行 up。以上流程不清除数据库。

单次探测仍限 6 秒，仿真业务超时不变。若总等待超时，检查 Core 与代理各自日志、依赖是否齐全及卷名，不要重新初始化。启动后须实际登录、连续求解并验证换号清表。
