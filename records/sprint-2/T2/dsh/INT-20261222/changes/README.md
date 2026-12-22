# changes 说明（developer，S2-4号-INT-20261222）

## 变更总览（两段：测试段 → 实现段）

| 文件 | 说明 | 行数 | sha256 |
|---|---|---:|---|
| `harness/tests/test_int_harness.py` | 冻结验收测试（10 方法）；实现段未改动 | 693 | `611fa8e3a4e1afab66f03dd15f532453a19f2213e60b1a8bde0324848f1a4d49` |
| `harness/int_harness.py` | 新增实现（仅标准库） | 2525 | `d21763a3b537cfda60d55337f0c9072c93a658b7ada026cd270dbedffcac9f6b` |
| `harness/README.md` | 新增使用说明/真实模式边界 | 103 | `287e026e5606769c8f9b0cd280d2cb1b83766bae08834d1bd49f74b19acf8671` |
| `handoffs/developer-to-tester.txt` | 交接原文（99 字） | 1 | — |

差异与证据：
- 测试新增差异 `changes/developer-tests-add.diff`（对应当前 v2，693 行）。
- 测试改前快照 `changes/developer-tests-v1.py`（660 行，sha256 `f5d45ec6…a636`）；
  修订差异 `changes/developer-tests-v1-to-v2.diff`（`diff -u`，+33/-0，不提交 Git）。
- 实现新增差异 `changes/harness-implementation-add.diff`（`harness/int_harness.py` 与
  `harness/README.md` 两个新增文件，`diff -u /dev/null` 拼接，不提交 Git）。
- `logs/developer-red-preview.*`（v2 测试、实现缺失时：exit 1，`ModuleNotFoundError`）。
- `logs/developer-green-local.*`（最终本地验收：exit 0，`Ran 10 tests in 22.870s` / `OK`；
  stdout 空，stderr 为 unittest 输出）。
- `logs/developer-real-smoke.txt`（真实模式真实 HTTP 冒烟：对合成参考桩以
  `INT_BASE_URL`+6 令牌运行 `--real`，11 通过/14 阻塞/0 失败，exit 1；见下）。
- 未运行 evidence_runner；未提交/推送 Git；未改 `harness/tests/`、requirements/、task-packets/、
  first-output/、meterials、根判断 CSV。

## 理由

按两段式 TDD：测试段先冻结「验收测试即设计」，实现段以最小实现满足全部冻结测试。
- 测试冻结：25 个稳定检查 ID 与合成自检报告结构；22 个命名变异各自的精确命中检查集合；
  参考桩 HTTP 行为（401/403、入口拒绝无副作用、1.25/1.0 独立数值、历史投影、分页/同毫秒排序、
  404 等价、504/503、下游映射、恢复重试、重启持久化）；真实模式缺配置/不可达时 25 项全阻塞、
  退出码非 0、结果文件、合成不计入真实通过数。
- 实现：`harness/int_harness.py` 仅标准库，提供 in-process 回环参考桩 + 可注入故障的下游替身，
  每检查/每变异独立环境（独立临时历史文件），同毫秒分页用固定时间戳/固定 runId 种子数据。

## lead 复核后的测试修订（v1 → v2，2026-12-22；red 已冻结）
1. **成功响应严格键集**：顶层恰为 `{runId,caseId,loadFactor,converged,buses,lines}`；
   bus 项 `{id,voltagePu}`、line 项 `{id,loadingPercent}`；自检 `_assert_success_values` 同样校验。
2. **真实默认时限常量**：`REAL_TOTAL_TIMEOUT=5.0`、`REAL_CONNECT_TIMEOUT=2.0`；
   合成缩放（0.4s/0.3s、慢正文 1.2s）只作用于合成环境，不改真实默认。
3. **UUID 大小写**：大写 runId 详情返回 200 且与规范小写响应深等；合成检查
   `history_uuid_detail_rules` 也覆盖大写查询。

## 实现要点

- **合成自检**：`run_selfcheck()` 依次跑参考桩与 22 个变异，每个变异跑全部 25 项；
  `hit_ids` 与 `expected_hit_ids` 精确相等、`missed_expected_ids`/`unexpected_hit_ids` 为空
  才算检出。报告标注 `mode/label="synthetic_selfcheck"`、`counts_as_real=false`；
  参考桩与每个变异结果均带 `label="synthetic_selfcheck"`、`counts_as_real=false`。
  参考桩 25/25 通过，22/22 变异被精确命中。
- **参考桩语义**：入口校验（严格单 JSON、拒重复键/尾随内容/额外字段、caseId 空白与未知算例、
  倍率闭区间 [0.5,1.5]、4096/4097 字节、媒体类型）；受理后先生成 runId/UTC 毫秒时间再调下游，
  无重试；下游 422/400/404/413/415 匹配受控码才透传，500/502/快速 504/无效成功体→502，
  503→503，拒连→503，超时→504；成功/失败各同步写一条历史；列表/详情投影、排序、
  分页计数、404 统一提示、`tenantId+userId` 双重过滤均按 G0 v2。
- **真实模式**：`--real` 使用 `INT_BASE_URL` + 6 个 `INT_TOKEN_*`，预检
  （GET 历史页，3s 超时；401/403 视为令牌无效）失败时 25 项全 `阻塞`、exit 1；
  通过预检后对真实目标真正发 HTTP。令牌获取/登录不在范围，工具只用外部提供的 Bearer 令牌。
  11 项（`auth_engineer_allowed`、两个倍率数值、成功历史语义、UUID 详情、非法分页、
  5 项隔离）可自动执行；14 项因需下游调用观测/空历史固定数据集/故障注入/停服恢复/重启而
  `阻塞`，不计通过；因此真实目标通常 exit 1（阻塞≠失败≠通过），逐项状态与 summary 留证。
  真实模式不启动合成桩、不运行变异自检，`synthetic_selfcheck_counted=false`。
- **证据/日志**：真实模式 `--result-file` 缺省写 `./int_harness_real_result.json`；
  `--selfcheck` 缺省只打印 JSON。测试/自检不读取环境中的 `INT_*`（真实模式除外）。

## 尚未覆盖 / 边界
- 令牌获取、登录、页面/浏览器 UI、数据库直查不在本工装范围；真实模式 14 个阻塞项需在隔离实例
  用外部证据（下游调用计数、数据库核查、停服/恢复、重启、固定数据集）另测；真实运行写历史，
  仅可指向隔离/测试实例。
- 合成求解替身只对契约表 0.5/1.0/1.25/1.5 返回独立数值，其他合法倍率仅用于入口/边界验证。
- 未做 Git 提交/推送；官方 green 由 lead 运行 evidence_runner。
