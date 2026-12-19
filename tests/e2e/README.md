# SIM 新功能测试

[24项用例草案](cases.md) · [机器可读用例](cases.json) · [测试数据与独立参考](../fixtures/README.md)

用例的“模块”字段已按主要受测边界拆分：`core` 负责认证、权限、隔离和历史接口，`productservices` 负责仿真计算与错误状态，`webconsole` 负责页面、路由和会话；跨边界链路用 `/` 连接，不能据此把未执行的设计项算作模块通过。

关联 Issue #9。G0 v1 已由组长在 `docs/requirements.md` 与 `docs/architecture.md` 固定第一轮角色、请求、错误映射、算例和数值容差；本套件保留第二轮倍率、历史、分页及隔离用例为未冻结范围。第一轮真实链路应按 `POST /api/simulation/run` 及 `two-bus-20kv-v1` 执行，并将权限拒绝、异常注入和页面结果分别留证。

同学1 PR #11 的固定算例可单独检查导出结果，不能替代 SIM-RUN/SIM-NUMERIC 的真实集成。组长 `records/sprint-1/S1-b/`、同学2 `records/sprint-1/B1/` 和同学3 `records/sprint-1/U1-b/` 的结果作为依赖材料引用；本成员的独立复验仍须单独记录，不把他人结果计入本人的通过数。

执行记录格式采用本轮 results.json，分别保存首次和复测。缺陷登记使用 records 下 defects.md。先保留失败记录，模块作者修复后在新目录按新版本执行原用例及受影响BASE/SIM，不覆盖首次结果。

## Sprint 2 独立系统入口

`verify_t2_contract.py` 使用 Python 标准库直接调用真实 Core，独立核对默认/显式 `1.0`、`0.5`、`1.25`、`1.5`、越界和非法类型、历史摘要/详情、分页参数及独立数值参考。它不创建账号、不把令牌写入文件；两组隔离账号准备完成后再设置 `SIM_ENGINEER_TOKEN_B` 和 `SIM_ENGINEER_TOKEN_C`，否则只执行单账号检查并明确标记隔离项跳过。

```sh
SIM_CORE_URL=http://127.0.0.1:28280 \\
SIM_ENGINEER_TOKEN="$TOKEN_A" \\
SIM_ENGINEER_TOKEN_B="$TOKEN_B" \\
SIM_ENGINEER_TOKEN_C="$TOKEN_C" \\
python3 -B tests/e2e/verify_t2_contract.py
```

输出中的成功响应只用于即时断言，不保存令牌或完整响应；正式运行仍需在 `records/sprint-2/T2/` 留存提交、环境、脱敏结果、退出码和复测链接。
