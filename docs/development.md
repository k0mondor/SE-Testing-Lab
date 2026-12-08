# 开发开工说明

1. 课程提供的代码保留在meterials/code；开发副本为app。
2. 先阅读app/doc/build-from-source.md和app/script/test/README.md。原文要求JDK25、Maven3.9+、Node22、pnpm9+及Python。
3. 首先验证原系统构建、启动和基线测试，保留失败结果。构建脚本跳过测试，不能视为测试通过。
4. 多Agent工具先验收冻结，再进入正式功能开发。
5. 本仓库尚无已验证的一键启动命令，部署验证后补充。
