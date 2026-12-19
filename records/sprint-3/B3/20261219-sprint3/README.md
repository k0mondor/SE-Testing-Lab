# Sprint 3 后端：多算例校验、负荷快照与 4.4.3 升级

执行日期：2026-12-19。基线为最新 main 2e1db8d（含已合并 PR #27、G0 v2 与 Sprint 3 提案）。任务 Issue [#42](https://github.com/k0mondor/SE-Testing-Lab/issues/42)，分支 feat/42-sprint3-multicase。范围是同学2的 B3 后端。

## 结论

后端候选实现保留双节点默认/倍率契约，新增三节点双负荷校验、严格结果验证、提交时负荷快照、成功/失败持久化、历史摘要/详情还原和正式4.4.3.0迁移。父模块回归56/56通过；真实PostgreSQL空库/升级/强制重放通过；真实core HTTP与真实pandapower临时参考服务183条检查通过。

官方同学1三节点服务尚未合入。本目录的 reference_service.py 是同学2用仓库锁定 pandapower 3.5.6 运行的临时联调参考，用来验证 core→真实求解器→历史链路；不能记为同学1交付或同学4独立数值验收。正式S1到位后仍需按其实际响应复验。

## 有效红灯与实现

- red-compile.txt、red-compile2.txt 保留新增测试自身漏声明异常/字符串拼接的编译修正；不把它们计作功能红灯。
- red.txt 是修正测试后的有效功能红灯：新增6项中5项因目标功能未实现失败（三节点有效请求被400拒绝、错误下游形状未到502、失败快照/缺项语义未实现），旧双节点兼容用例已通过。红灯日志只来自未实现三节点时的原main代码。
- SimulationController 以caseId区分模型，严格解析双节点/two或三节点/three。三节点只接受caseId与loads；loads恰两个，BUS-A/BUS-B各一次、顺序不限；每项仅busId/pMw/qMvar；p∈[0,2] MW、q∈[0,0.6] Mvar，有限JSON数字。拒绝布尔、字符串、null、非有限/溢出、重复/缺失/未知ID、额外字段、重复键、尾随、混用loadFactor与loads及错误两节点字段，均400且无下游调用/无历史。
- 三节点内部正文只含caseId和规范化loads，保留提交顺序；数值以双精度规范JSON输出(1与1.0数值等价)。双节点仍省略默认倍率的内部字段，显式倍率时才发送loadFactor。身份、租户、runId、endpoint不转发。
- 三节点下游成功体仍严格只有caseId/converged/buses/lines；buses恰BUS-SLACK/A/B，lines恰LINE-1/2，ID唯一且数值有限。缺失、重复、未知ID、非有限、额外字段、错误模型/converged均502且不返回部分结果。
- 双节点公开响应保持runId/caseId/loadFactor/converged/buses/lines。三节点公开响应为runId/caseId/loads/converged/buses/lines，省略loadFactor。失败仍固定安全错误。
- 受理后的三节点成功、下游失败、服务停止均保存loads_json快照；拒绝不写。旧双节点历史继续保存load_factor且loads_json为空。
- SimulationHistoryController列表/详情以原JSON结构兼容旧记录：双节点返回loadFactor且省略loads；三节点返回loads且省略loadFactor。列表无result；成功详情result与当次响应等价；失败保留快照和errorCode、无result。查询只读持久化快照，不用当前表单重建。归属仍仅认证工程师本人的tenantId+userId。
- 版本升到4.4.3-SNAPSHOT（规范化4.4.3.0），core/connectivity/edgeruntime共81个POM同步。新增V4_4_3_0Migration和upgrade/lts/4.4.3.0/schema_update.sql：load_factor可空、添加loads_json VARCHAR(512)、移除旧无条件倍率约束、添加双模型互斥与范围检查；4.4.1.0/4.4.2.0历史槽保留。

## 模块测试

最终命令：

~~~~sh
GIT_CONFIG_COUNT=0 mvn -o -B -ntp -nsu \
  -f app/deliverable/core/src/application/pom.xml \
  -Dtest=ReportStoreContractTest,CustomerAssignmentRoutesTest,SimulationControllerTest,SimulationMulticaseControllerTest,SimulationHistoryControllerTest,SimulationHistoryServiceTest,SimulationHistorySchemaTest,SimulationClientTest,SimulationJwtTest,UserRoleAssignmentTest,SimulationEngineerValidatorTest,UnreadableRequestBodyHandlerTest,BaseControllerExceptionMappingTest \
  -Dsurefire.failIfNoSpecifiedTests=false test
~~~~

module-tests.txt：**56/56通过**，0失败/错误/跳过，BUILD SUCCESS。计数：ReportStore5、CustomerAssignment7、SimulationController13、新增Multicase6、HistoryController4、HistoryService6、HistorySchema2、SimulationClient3、JWT1、RoleAssignment2、EngineerValidator3、UnreadableBody3、BaseController1。新增覆盖默认/上下界/乱序、双模型混用与所有非法类型、下游形状、成功/失败快照、旧历史结构、schema/迁移版本；原角色、安全400、超时与历史回归通过。

app/script/test/run.sh java已注册新增测试并全通过，见registered-java-suite.txt。core-application-build.txt记录4.4.3-SNAPSHOT boot JAR构建成功。

## 真实 PostgreSQL 与迁移

环境：隔离 PostgreSQL 16.16，JDK25，真实安装器和可启动core。数据库均为临时验收库，凭据未提交。

1. **真实4.4.2旧库**：在隔离worktree用已合并main 2e1db8d的安装器初始化b2s3upgradecore/events。upgrade-before.txt记录schema_version=4004002000、历史列为run_id,tenant_id,user_id,case_id,load_factor,created_at,status,result_json,error_code（无loads_json），随后直接写入两条旧双节点历史：成功倍率1.25与失败NOT_CONVERGED倍率0.5，含已知租户/用户归属。
2. **自动升级**：启动最终4.4.3 JAR连接旧库。upgrade-migration.txt记录发现10个迁移、Version increased 4.4.2.0→4.4.3.0、Applied schema/migration 4.4.3.0及patch完成。upgraded-schema.txt记录schema_version=4004003000、load_factor可空、loads_json存在、case_input/outcome/pkey约束、三索引（2归属+主键），两条旧记录的行数、归属、倍率、状态、错误码、结果字节265与原值完整保留。
3. **空库**：用4.4.3安装器在全新b2s3freshcore/events安装成功。fresh-schema.txt记录同样版本4004003000、双模型列与约束、三索引。
4. **幂等重放**：对已升级库设SKIP_PATCH_VERSION_CHECK=true再次启动新core，upgrade-retry.txt记录再次Apply 4.4.3.0成功；upgrade-retry-check.txt保存随后查询：版本仍4004003000、行数仍2且旧内容不变。
5. **数据库约束直测**：VerifySprint3Constraints.java与database-constraints.txt：两节点带loads、两节点缺倍率、倍率越界、三节点带倍率、三节点缺loads、未知case均SQLState23514拒绝；超长loads由VARCHAR(512)以22001拒绝；合法三节点(factor null+规范loads)接受并清理。

## 真实 HTTP、快照、独立数值参考与隔离

verify_sprint3.py 通过真实工程师登录令牌驱动最终core；它自启临时 reference_service.py，使用真实pandapower 3.5.6 与 Flask/Waitress 服务。脚本还从 http-evidence.json 保存脱敏结果。真实HTTP共 **183条检查PASS**：

- 真实账号：engineer_a1/a2同租户、engineer_b1异租户全部密码登录，profile authority正确。
- 旧记录兼容：在最终空库schema预置一条旧双节点记录后，真实GET列表/详情返回loadFactor=1.25且无loads；双节点新请求倍率1.5仍返回旧6字段，详情result一致。
- 三节点场景：默认、仅提高B有功、仅改变B无功、B有功/无功同时改变、零负荷、逆序及上界；另租户B真实三节点运行。每次核对公开字段、提交顺序/数值快照、无loadFactor、详情result与当次响应等价、UTC时间在请求窗口内、列表只含安全摘要。
- 独立数值对照：脚本不调用pandapower计算参考，而用文档参数的径向网络前推回代固定点(复功率/线路阻抗)求电压与线路电流，再对照pandapower结果。最大电压绝对误差2.22e-16 p.u.，最大负载率误差4.65e-12个百分点，均小于1e-8 / 1e-5容差。零负荷得到全1.0 p.u.、两线路负载率0。此为主任务开发自测，不是同学1/4独立验收。
- 入口拒绝：缺loads、混用loadFactor+loads、两节点带loads、重复bus、P/Q超上界、布尔P、伪造tenant/user、带loads的未知模型、重复loads键均400且不增历史；普通未知case仍404 UNKNOWN_CASE，保留G0 v2。这是对草案“未知模型400”冲突的当前实现，已在Issue/文档登记待确认。
- 租户隔离：A2看到0条A1记录；B1只看到自己1条三节点成功，列表含loads且无loadFactor/result；A2/B1读A1详情均404 HISTORY_NOT_FOUND，A1读B1详情同404/同消息；伪造owner查询参数不扩大A1总数。
- 停服与恢复：停止临时pandapower服务后，A1的有效三节点请求返回503 SIMULATION_UNAVAILABLE，历史新增一条带提交时loads快照和安全errorCode、无result/loadFactor的失败；恢复服务后同请求成功并再留一条结果。最终A1共10条(旧预置1+双节点1+三节点成功6+失败1+恢复1)，加B1一条共11条。
- 持久化明细：stored-history.txt显示两节点行load_factor非空/loads_json NULL；三节点行load_factor NULL/loads_json为规范化快照；成功有result_json(约375–435字节)，失败result空/error_code=SIMULATION_UNAVAILABLE。最终按本人数据执行pageSize1/2/3/100与末页分页，顺序稳定。

## 范围、边界与待确认

- **官方依赖**：同学1的三节点S1实现尚未出现/合并。临时参考服务只读提交自己的契约测试桩，不等于官方服务；接入官方服务后需按真实响应确认顺序/精度/错误并重跑真实联调。
- **接口草案冲突**：docs/sprint-3-simulation.md写未知模型400，G0 v2/旧回归写未知caseId404。当前保留普通未知404，把携带loads的未知/畸形多算例输入400，待组长裁定。若统一改400，只需调整入口映射及回归，不影响存储。
- **数值判定独立于核心源码但非正式独立验收**：前推回代仅用于开发自测；正式验收由同学4用独立参考核对最终S1镜像，页面拓扑/刷新还原/账号切换由同学3/4联验。
- **部署**：最终Docker/Windows多算例升级、原平台回归、性能/高可用/安全由同学5/4及组长完成。本机真实PostgreSQL不是最终部署包。
- **快照表示**：快照保留数值与提交顺序，按双精度规范化序列化；不承诺保留JSON词法格式(1与1.0等价)。结果上限8192字节，快照服务与列限制512。
- 可选越限颜色/曲线比较属于前端呈现，不新增后端协议；不实现自由绘图、电磁暂态或通用电路编辑。
- DSH四角色真实复核记录见 [dsh/README.md](dsh/README.md)。
- DSH tester独立复跑其指定6类模块测试34/34通过（exit0）；主任务在审计后补齐保存路径NULL_UUID拒绝并重跑父回归56/56。官方S1和最终部署仍待团队其他成员，详见DSH报告的边界。
