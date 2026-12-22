# INT 测试工装（harness/int_harness.py）

S2-4号-INT 的独立接口测试工装：仅用 Python 标准库，提供
**合成参考桩 + 25 项检查 + 22 个命名变异自检** 与 **真实模式 HTTP 检查**。
契约依据：`docs/simulation-contract-v2.md`（G0 v2）。验收测试为
`tests/test_int_harness.py`（已冻结，不在实现段修改）。

## 运行

在 `harness/` 目录：

```sh
# 1) 验收测试（离线；参考桩只绑定 127.0.0.1）
python3 -B -m unittest discover -s tests -v

# 2) 合成自检（合成结果，标注 synthetic_selfcheck，不计入真实通过数）
python3 int_harness.py --selfcheck [--result-file selfcheck.json]

# 3) 真实模式（真正向 INT_BASE_URL 发 HTTP；见下方环境变量）
INT_BASE_URL=http://127.0.0.1:8080 \
INT_TOKEN_A=... INT_TOKEN_B=... INT_TOKEN_C=... \
INT_TOKEN_SYSTEM_ADMIN=... INT_TOKEN_TENANT_ADMIN=... INT_TOKEN_USER=... \
python3 int_harness.py --real [--result-file real.json]
```

- `--selfcheck`：退出码 0 当且仅当参考桩 25 项全通过且 22 个变异全部被预期检查集合检出；
  未给 `--result-file` 时只打印 JSON。
- `--real`：未给 `--result-file` 时写 `./int_harness_real_result.json`。
  退出码 0 当且仅当 25 项全部 `通过`；任何 `失败` 或 `阻塞` 均为非 0。
- 两种模式都只向 stdout 打印结构化结果 JSON；测试/自检的 stderr 为空（仅 unittest 输出）。
- `--selfcheck` 结果 `mode/label="synthetic_selfcheck"`、`counts_as_real=false`；
  `--real` 结果 `mode/label="real"`、`counts_as_real=true`、`synthetic_selfcheck_counted=false`。
  合成桩与变异结果绝不会写入真实通过数。

## 合成模式（`--selfcheck` / `run_selfcheck()` / `SyntheticEnvironment`）

- 全部在本机回环（`127.0.0.1` 随机端口）启动：参考桩实现三接口与内存/临时文件历史；
  下游求解替身可切 `success`、`slow_body`、`error_422`、`error_502`、`error_500`、
  `error_503`、`error_504`、`invalid_body`，并可停服/恢复（真实连接拒绝）。
- 每个检查项、每个变异都使用**全新环境**（独立临时历史文件），互不污染；
  同毫秒分页用固定时间戳/固定 runId 种子数据。
- 每个变异跑全部 25 项检查，报告给出 `hit_ids`、`expected_hit_ids`、
  `missed_expected_ids`、`unexpected_hit_ids`；`unexpected_hit_ids` 为空表示无误伤，
  命中集合精确等于预期。`all_passed` 需参考桩通过且 22 个变异全部被精确检出。
- 合成时序按契约语义缩放：`SYNTHETIC_CONNECT_TIMEOUT=0.3s`、
  `SYNTHETIC_TOTAL_TIMEOUT=0.4s`、慢正文延迟 1.2s（仍晚于总时限，验证 504 与落库）。
  缩放只作用于合成环境，**不改真实默认**：`REAL_TOTAL_TIMEOUT=5.0`、
  `REAL_CONNECT_TIMEOUT=2.0`（契约 §3），验收测试断言这两个常量。
- 23 个合成运行（参考桩 1 + 变异 22）约 20 秒。

## 真实模式（`--real` / `run_real_checks()`）

环境变量（全部必填；缺失任意一项 → 25 项全部 `阻塞`，退出码 1）：

| 变量 | 用途 |
|---|---|
| `INT_BASE_URL` | 目标 origin（如 `http://host:port`，不含 `/api`；支持 http/https） |
| `INT_TOKEN_A` / `INT_TOKEN_B` / `INT_TOKEN_C` | 租户 T1 工程师 A、同租户工程师 B、异租户工程师 C 的已登录令牌 |
| `INT_TOKEN_SYSTEM_ADMIN` / `INT_TOKEN_TENANT_ADMIN` / `INT_TOKEN_USER` | 系统管理员、租户管理员、普通用户令牌 |

- 令牌获取/登录不在本工装范围：本工具不调用登录接口，只使用环境变量提供的
  Bearer 令牌；未提供或过期即按阻塞/无效处理。目标版本须与 G0 v2 契约一致。
- 预检：配置齐全 → 以 `INT_TOKEN_A` 请求 `GET /api/simulation/history?page=0&pageSize=1`
  （3s 超时）。连接失败/拒绝/超时 → 25 项全部 `阻塞`；探测返回 401/403 →
  25 项全部 `阻塞`（令牌无效）。**连接失败、探测失败、合成自检都不记为通过。**
- 预检通过后，对真实目标真正发 HTTP：
  - 自动可跑（11 项，均只依赖 HTTP 可观察行为，已兼容账号已有历史）：
    `auth_engineer_allowed`、`run_multiplier_1_25_values`、`run_multiplier_1_0_values`、
    `history_success_semantics`、`history_uuid_detail_rules`、`history_pagination_invalid`、
    `isolation_same_tenant_read`、`isolation_same_tenant_list`、
    `isolation_cross_tenant_read_equivalence`、`isolation_cross_tenant_counts`、
    `isolation_account_switch`。
  - 标 `阻塞`（14 项，缺关键断言/环境能力，不计通过）：
    - 权限/入口拒绝（`auth_anonymous_401`、`auth_system_admin_403`、
      `auth_tenant_admin_403`、`auth_regular_user_403`、`entry_invalid_multiplier_rejected`、
      `entry_other_validation_rejected`）：需观测“拒绝不调用下游/不落库”，
      工装无实时下游调用计数与隔离核查能力 → 阻塞。
    - `history_failure_semantics`、`fault_*`（4 项）：需下游故障注入（慢正文、拒连、
      422/502/500/503/504、无效成功体）与停服/恢复 → 阻塞。
    - `history_pagination_bounds`、`history_same_millisecond_order`：需空账号历史与固定数据集 → 阻塞。
    - `restart_persistence`：需环境侧重启被测服务 → 阻塞。
- 注意：真实模式对可跑项会**真实创建运行记录**（写历史），仅可指向隔离/测试实例，
  勿对生产或有价值数据的环境执行；`run_multiplier_*` 等还会消耗一次求解。
- 因 14 项固定为阻塞，真实模式对真实目标通常以非 0 退出：`阻塞` 既不是 `失败`，
  也不是 `通过`；请按结果 JSON 的逐项状态与 `summary`（total/通过/失败/阻塞）留证。
  需要完整真实通过结论时，应对阻塞项在隔离实例用外部证据（下游调用计数、
  数据库核查、停服/恢复、重启、固定数据集）另测，并按 R8 只把“版本匹配且断言完整”
  的真实运行计入通过数。
- 结果 JSON 字段：`schema`、`mode="real"`、`label="real"`、`counts_as_real=true`、
  `synthetic_selfcheck_counted=false`、`target.baseUrl`、`blocked_reason`、
  `checks[{id,status,detail}]`（status ∈ 通过/失败/阻塞）、`summary{total,通过,失败,阻塞}`。
  `blocked_reason` 在整体阻塞或存在阻塞项时非空。
- 真实验证项与合成检查项共用 25 个稳定检查 ID；真实模式不运行变异自检，也不启动合成桩。

## 限制与边界

- 只实现契约的公开三接口与下游映射；不涉及页面/Web 控制台（UI 断言需另测）。
- 真实模式单次 HTTP 客户端超时为 15s（页面等待上限 10s 的余量）；实际求解端/接口
  时限由被测系统执行。真实默认时限常量（5.0s/2.0s）供实现与后续扩展使用。
- 合成求解替身只对 0.5/1.0/1.25/1.5 四个契约倍率返回独立数值表；其他合法倍率仅用于
  接口校验场景（如 4096 字节边界用例），不用于数值断言。
- 目录内 `tests/` 为冻结验收测试（哈希由 evidence_runner 校验），实现段未改动；
  本文件与 `int_harness.py` 为新增实现文件。
