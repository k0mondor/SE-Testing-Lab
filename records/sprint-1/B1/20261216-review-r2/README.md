# PR #10 第二轮 Review 修复记录

日期：2026-12-16。基线：`2f7cdfe`。本轮只处理组长第二轮 Review 的两个边界问题，不扩展到历史、倍率或页面。

## 修复内容

1. **完整交换的总超时**：`SimulationClient` 保留 `HttpRequest.timeout`，同时以 `sendAsync` 返回的完整响应 future 为总时限调用 `get(requestTimeout)`；只有响应头和整个正文都读取完成才算成功。到期后调用 `cancel(true)`、抛出 `HttpTimeoutException`，控制器映射 `504 SIMULATION_TIMEOUT`。中断同样取消 future 并保留中断标记。
2. **纯空白算例 ID**：控制器以 `caseId.textValue().isBlank()` 判断空 ID，纯空白返回 `400 INVALID_INPUT`；非空字符串不裁剪并继续严格匹配，未知或带前后空格的标识返回 `404 UNKNOWN_CASE`。

[接口说明](../../../../docs/backend-sprint1.md)已同步总超时范围和纯空白规则。

## 红灯与回归

- 修复前红灯 [red-r2.txt](red-r2.txt) / [exit 1](red-r2.exit)：Controller 9 项中 2 项失败、Client 3 项中 1 项失败，共 **3 项有效失败**。
  - 纯空白 caseId 的旧结果 404，预期 400。
  - 下游先发响应头/首字节、再延迟正文时，控制器等待 512ms（请求时限100ms），错误返回 200。
  - 客户端读取延迟正文时未抛总超时异常。
- 修复后隔离回归 [focused-green-r2.txt](focused-green-r2.txt) / [exit 0](focused-green-r2.exit)：Controller 9、Client 3，共 **12/12 通过**；实际 100ms 总超时在控制器 **109ms**、客户端 **104ms** 返回。
- 完整 application 定向回归 [application-tests-green-r2.txt](application-tests-green-r2.txt) / [exit 0](application-tests-green-r2.exit)：Controller 9、Client 3、JWT 1、角色分配 2、校验器 3，共 **18/18 通过**，0 失败/错误/跳过。

## 第三次 DSH 真实复核

本轮 Review 明确要求按 DSH 流程保留修复和复验，因此在原两次记录之外新建任务 `B1-PR10-R2-20261216` 和新主会话，没有覆盖旧记录：

| 角色 | 新会话 ID | 可见事件 | 导出 |
|---|---|---:|---|
| 项目经理 | `session-c646ef19-09e2-4d4d-b6df-1a8632101c1c` | 81 | [project-manager.md](dsh/sessions/project-manager.md) |
| 需求分析师 | `94368eac-8561-4ad9-bdff-318057b52d18` | 36 | [requirements.md](dsh/sessions/requirements.md) |
| 开发工程师 | `723e9a1d-da44-4135-8f3b-2d9cd6fcdf5c` | 12 | [developer.md](dsh/sessions/developer.md) |
| 测试工程师 | `e5603fa3-bb1a-42c5-b22e-517171da999e` | 36 | [tester.md](dsh/sessions/tester.md) |

关系、模型与源哈希见 [dsh/sessions/index.json](dsh/sessions/index.json)，工具调用和实际结果全部成对保留：主会话36对、需求16对、开发4对、测试15对。导出继续排除模型内部 reasoning 与凭证。

DSH 结论见 [dsh/REPORT.md](dsh/REPORT.md) 和 [handoff/](dsh/handoff/)：

- requirements 两条整改映射齐全。
- developer 只读审查未发现阻断缺陷；总超时、取消、504、isBlank 与严格匹配均与说明一致。
- tester 独立复跑 focused **12/12**；application 标准命令先因沙箱禁止写 `~/.m2` 环境失败两次，原始失败完整保留，随后用等价 `mvn -o -nsu ...` 离线绕行成功 **18/18**，exit 0、24.31s。离线参数只避免 Maven 写跟踪文件，未修改测试内容或结果。
- tester 日志记录控制器约108–109ms、客户端约101–105ms 返回总响应超时。

## 未扩展范围

历史、倍率、完整页面联调等继续由后续任务跟踪。本轮 DSH 未独立启动真实 core/S1，真实账号与故障注入继续引用之前已提交证据；本轮无需重新搭建外部服务，因为两个修复均由精确的 HTTP 延迟正文和控制器/客户端自动化直接覆盖。
