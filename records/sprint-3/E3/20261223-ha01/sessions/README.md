# HA-01 · DSH 四角色会话索引

[任务 #67](https://github.com/k0mondor/SE-Testing-Lab/issues/67) · [#74 补交要求](https://github.com/k0mondor/SE-Testing-Lab/pull/74#issuecomment-8021052903) · [原报告](../report.md) · [原会话登记](../runner/dsh-sessions.json)

任务 `E3-HA01-20261223`，业务候选 `8d740a1`，原始基线 `77d23d4`。四份会话发生于 12 月 23–24 日。12 月 26 日从已有 DSH 历史导出，未调用模型或重新运行 Docker。

## 文件与父子关系

主会话 M 为 `session-aeade5c6-6e20-42b3-b1f9-612acd2d1794`。实际预设取自会话头 `agentPreset`，子会话的 `parentSession` 均指向 M，并与 M 的分派记录双向核对。摘要按提交文件的 Git 原始字节计算。

|角色与文件|实际预设|会话 ID|父会话|SHA-256|
|---|---|---|---|---|
|[项目经理](project-manager.md)|project-manager|session-aeade5c6-6e20-42b3-b1f9-612acd2d1794|无|2ec599f696e733beb13668f8f6fea8a946b9658185f0fa02502a0270a66b8ee1|
|[需求分析](requirements-analyst.md)|requirements-analyst|1bfa2882-4a7e-4f3e-bac3-70acaaaddff7|M|4a0030f684feb4246c83ced3fc9cef02ff4c0b2ed8fa07999ad7ae9a41c91c9c|
|[测试工程师](test-engineer.md)|test-engineer|b1574d30-a95e-411b-897f-c101a2b0b6c7|M|0163c2acbf1610323d56b6509344923b2ec27bff51e0de94cc0f7a255851e870|
|[开发工程师](developer.md)|developer|d5658c3c-9202-40ce-987e-554b80ec616e|M|16e8ab3bb3f3905e8602070c0847fe22bacd36443c21b083402d4d2e0add44c8|

## 从指标回看决策

|问题|原会话定位|
|---|---|
|交付与测试依据|项目经理分派[需求](project-manager.md#e511)、[测试](project-manager.md#e716)、[开发](project-manager.md#e731)。需求角色[写入工作区](requirements-analyst.md#e226)并[说明权限限制](requirements-analyst.md#e231)。测试角色[写入副本名称断言](test-engineer.md#e168)、[交接 32 个测试方法](test-engineer.md#e182)。项目经理[红测 41 项中 32 项失败](project-manager.md#e870)，[确认后通知开发](project-manager.md#e899)。|
|为何单测通过仍有 503|开发角色的[路由器返回名称](developer.md#e184)，[代理初版却读取对象属性](developer.md#e296)。[开发自测](developer.md#e435)和[修正复制路径后的绿测](project-manager.md#e1022)没有覆盖这处真实调用。项目经理[首次冒烟两个模型均 503](project-manager.md#e1210)，[重试仍失败](project-manager.md#e1344)，[调用栈指向字符串没有 name 属性](project-manager.md#e1513)。|
|修复后如何确认|项目经理[按名称查对象](project-manager.md#e1547)、[建立映射](project-manager.md#e1559)，[两模型冒烟均为 200](project-manager.md#e1571)，[41 项回归及配置检查通过](project-manager.md#e1609)。对照[首次冒烟](../evidence/smoke-ha01.txt)和[修复后冒烟](../evidence/smoke-ha01-fixed.txt)。|
|恢复计时如何调整|开发初版[从 start 命令发出计时](developer.md#e326)。项目经理在 [final](project-manager.md#e1630) 看到恢复阈值失败，[排除代理继承探针](project-manager.md#e1668)，[加入 StartedAt](project-manager.md#e1672) 并[记录命令耗时](project-manager.md#e1680)。[final2](project-manager.md#e1705) 仍失败，查询本身延后了第一批探测。随后[移除探测前查询](project-manager.md#e1713)、[改在探测后查询](project-manager.md#e1717)，[final3 成功](project-manager.md#e1735)，[两种时钟分别保留](project-manager.md#e1742)。|
|如何收尾|项目经理保留[首次交付错误](project-manager.md#e1927)、[首次 finalize 失败](project-manager.md#e1937)和[重交成功](project-manager.md#e1957)。原 runner 终态为 `ready-for-human`。[原运行记录](../runner/report.md)不变。|

## 采样边界与导出方式

[原 final3](../evidence/ha01-failover-final3.json) 两个方向各 29 次，合计 58 次采样均成功，历史增量与请求数一致，58 个运行编号互异。按停 1、停 2 的顺序，从容器实际启动到恢复副本首次成功分别为 7.942、11.489 秒。若从命令发出计时，分别为 104.376、130.996 秒。停机前最后一次和停机后第一次请求发起相隔 71.431、51.627 秒，未连续采样切换瞬间，不能据此推断零中断。仅限单机仿真层。

使用 DSH 0.2.2-rc.5 的 `formatSessionMarkdown` 导出任务和可见回复。按原事件序号补入角色消息和 61 组相关调用与结果摘录，重复的交付通知链接到原文。E 编号为会话内序号，时间为 UTC+8。工具块保留原描述、相关参数或代码选行及返回字段，省略无关调查和重复输出。隐藏本机路径、服务地址和敏感字段，乱码处显式标记。未包含内部推理、系统上下文或私有运行目录。
