# 架构与接口

拟采用：webconsole → core（权限、租户与记录）→ productservices中的仿真服务 → pandapower。具体实现待验证。前端不直接访问仿真服务。

接口设计需写明请求、响应、单位、错误码、超时及数据归属；上下游确认后再开发。沿用app/doc/architecture.md的模块边界。
