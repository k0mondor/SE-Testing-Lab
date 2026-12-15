# B1-DSH-20261215 实现后独立回归（tester）

基线：任务 #8 本地候选实现，未改任何源码/测试/配置；仅写入本目录。原始 stdout/stderr 合并保存在各 `.txt`，实际命令、cwd、退出码、耗时见对应 `.meta.txt`。

| # | 实际命令 | cwd | 退出码 | 耗时 | 结果 |
|---|---|---|---|---|---|
| 1 | `bash records/sprint-1/B1/20261214-local/run-focused.sh` | 仓库根目录 | 0 | 3.52s | SimulationControllerTest 6 项通过，0 失败/错误/跳过 |
| 2 | `GIT_CONFIG_COUNT=0 bash ../../20261214-local/run-focused.sh`（同义重跑，仅清除格式错误的 GIT_CONFIG_* 环境变量） | 本目录 | 0 | 3.36s | SimulationControllerTest 6 项通过，0 失败/错误/跳过 |
| 3 | `mvn -B -ntp -f app/deliverable/core/src/application/pom.xml -Dtest=SimulationControllerTest,SimulationJwtTest,UserRoleAssignmentTest,SimulationEngineerValidatorTest -Dsurefire.failIfNoSpecifiedTests=false test` | 仓库根目录 | 0 | 22.18s | 12 项通过，0 失败/错误/跳过：Controller 6、Validator 3、UserRoleAssignment 2、JWT 1 |

产物（相对本目录）：`run-focused-asis.txt` / `.meta.txt`、`run-focused-git-env-fixed.txt` / `.meta.txt`、`application-four-tests.txt` / `.meta.txt`。

失败分类：无功能失败。命令 1 输出首部出现 `error: missing config key GIT_CONFIG_KEY_0` / `fatal: unable to parse command-line config`，系本机 GIT_CONFIG_COUNT 与 KEY 不匹配的环境问题；因初始 cwd 即仓库根目录，脚本仍正确执行且退出码 0，不计作功能失败。命令 2 仅清除该环境变量后重跑，警告消失、结果一致。未修改测试或移走实现，未伪造红绿或 runner 状态。
