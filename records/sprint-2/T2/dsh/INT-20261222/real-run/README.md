# INT 真实执行轮摘要（2026-12-22）

## harness 真实模式两次运行
| 运行 | 结果文件 | exit | summary | counts_as_real | synthetic_selfcheck_counted |
|---|---|---|---|---|---|
| 干净环境（无 INT_*） | real-missing-config.json | 1 | total=25，通过=0，失败=0，阻塞=25 | true | false |
| 目标不可达（dummy 令牌） | real-unreachable.json | 1 | total=25，通过=0，失败=0，阻塞=25 | true | false |

命令、退出码、stdout、stderr 同目录留存：`real-missing-config.{cmd.txt,exit,stdout.txt,stderr.txt}`、`real-unreachable.{cmd.txt,exit,stdout.txt,stderr.txt}`。两次均未向真实目标发出业务请求：前者缺少必填配置，后者 `ConnectionRefusedError [Errno 61]`。不记为任何系统通过。

## 环境阻塞证据
- 就绪探测（第一轮遗留，同目录 `readiness/`）：java 仅占位（无法定位 Java Runtime）、mvn 缺失、Docker daemon 未运行、8080/8081/3000/5173 均连接拒绝、无 5432/3306/6379 监听、无 java/simulation/DB 进程；见 `readiness/commands.tsv` 与 01-15 原始输出。
- 无账号令牌、无页面构建/前端服务及浏览器自动化环境；真实响应一条未产生。

## 用例定稿
- `real-cases.csv`：26 条，阻塞 25、未执行 1（INT22-20 浏览器），通过 0、失败 0；缺陷ID=无、复测=不适用。
- `real-cases-draft.csv` 保留未改。

## 不计入声明
- app 静态契约检查 10 tests OK（exit 0，见 `readiness/13-static-contract.stdout.txt`）仅作静态补充，不计入系统通过数。
- 合成自检、变异自检及 harness synthetic 结果不计入真实通过数；本轮无任何用例真实通过或失败。
