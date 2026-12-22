"""INT 仿真接口测试工装（仅标准库）。

用法（在 harness/ 目录）::

    python3 -B -m unittest discover -s tests -v      # 验收测试
    python3 int_harness.py --selfcheck               # 合成参考桩 + 变异自检（不计入真实通过数）
    INT_BASE_URL=... INT_TOKEN_A=... ... python3 int_harness.py --real

合成模式完全在本机回环（127.0.0.1）启动参考桩与下游求解替身，不访问外网；
每个检查项使用全新环境，22 个命名变异各跑全部检查。自检报告标注
``synthetic_selfcheck`` 且 ``counts_as_real=false``，不计入真实通过数。
真实模式对 ``INT_BASE_URL`` 真正发 HTTP 请求，令牌由 ``INT_TOKEN_*`` 提供；
令牌获取/登录不在本工装范围内。缺配置、目标不可达或 A 令牌无效时全部检查
输出 ``阻塞`` 并以非零码退出，绝不把阻塞/合成结果记为通过。
"""

from __future__ import annotations

import argparse
import http.client
import json
import math
import os
import re
import shutil
import sys
import tempfile
import threading
import time
import traceback
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

# ---------------------------------------------------------------------------
# 契约常量（G0 v2）
# ---------------------------------------------------------------------------

CASE_ID = "two-bus-20kv-v1"
MAX_BODY_BYTES = 4096

# 真实模式默认时限（契约 §3）：总时限 5.0s，单次下游连接上限 2.0s。
# 合成自检用 SYNTHETIC_* 缩放值，绝不修改这两个真实默认。
REAL_TOTAL_TIMEOUT = 5.0
REAL_CONNECT_TIMEOUT = 2.0

# 仅合成模式使用的时序缩放（慢正文仍晚于总时限返回，语义与真实一致）。
SYNTHETIC_TOTAL_TIMEOUT = 0.4
SYNTHETIC_CONNECT_TIMEOUT = 0.3
SYNTHETIC_SLOW_BODY_DELAY = 1.2

UUID_RE = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$"
)

# 独立数值表：factor -> (BUS-LOAD voltagePu, LINE-1 loadingPercent)
NUMERIC_TABLE = {
    0.5: (0.9995997494508316, 15.075318337797864),
    1.0: (0.9991989968543008, 30.16272930776694),
    1.25: (0.9989984318420351, 37.71098120136258),
    1.5: (0.9987977407815526, 45.262270281756926),
}
VOLTAGE_TOLERANCE = 1e-8
LOADING_TOLERANCE = 1e-5

ERROR_MESSAGES = {
    "UNAUTHORIZED": "未登录或登录已失效",
    "FORBIDDEN": "无权访问",
    "INVALID_INPUT": "请求参数不合法",
    "UNKNOWN_CASE": "未知算例",
    "PAYLOAD_TOO_LARGE": "请求体过大",
    "UNSUPPORTED_MEDIA_TYPE": "不支持的媒体类型",
    "NOT_CONVERGED": "仿真未收敛",
    "SIMULATION_BAD_RESPONSE": "仿真服务响应异常",
    "SIMULATION_UNAVAILABLE": "仿真服务不可用",
    "SIMULATION_TIMEOUT": "仿真服务超时",
    "HISTORY_NOT_FOUND": "历史记录不存在",
    "GENERAL": "平台内部错误",
    "INTERNAL_ERROR": "平台内部错误",
    "NOT_FOUND": "接口不存在",
}

# 身份（合成）：A/B 同租户 T1 工程师；C 为 T2 工程师；其余非工程师。
IDENTITIES = {
    "A": {"userId": "user-a", "tenantId": "tenant-1", "role": "SIMULATION_ENGINEER"},
    "B": {"userId": "user-b", "tenantId": "tenant-1", "role": "SIMULATION_ENGINEER"},
    "C": {"userId": "user-c", "tenantId": "tenant-2", "role": "SIMULATION_ENGINEER"},
    "system_admin": {"userId": "sys-admin", "tenantId": "tenant-1", "role": "SYSTEM_ADMIN"},
    "tenant_admin": {"userId": "tenant-admin", "tenantId": "tenant-1", "role": "TENANT_ADMIN"},
    "user": {"userId": "ordinary-user", "tenantId": "tenant-1", "role": "USER"},
}
TOKENS = {
    "A": "synthetic-token-a",
    "B": "synthetic-token-b",
    "C": "synthetic-token-c",
    "system_admin": "synthetic-token-sysadmin",
    "tenant_admin": "synthetic-token-tenantadmin",
    "user": "synthetic-token-user",
}
TOKEN_TO_ROLE = {token: role for role, token in TOKENS.items()}

DOWNSTREAM_MODES = (
    "success",
    "slow_body",
    "error_422",
    "error_502",
    "error_500",
    "error_503",
    "error_504",
    "invalid_body",
)

# ---------------------------------------------------------------------------
# 检查 ID 与变异期望（冻结；顺序与验收测试一致）
# ---------------------------------------------------------------------------

CHECK_IDS = (
    "auth_anonymous_401",
    "auth_system_admin_403",
    "auth_tenant_admin_403",
    "auth_regular_user_403",
    "auth_engineer_allowed",
    "entry_invalid_multiplier_rejected",
    "entry_other_validation_rejected",
    "run_multiplier_1_25_values",
    "run_multiplier_1_0_values",
    "history_success_semantics",
    "history_failure_semantics",
    "history_uuid_detail_rules",
    "history_pagination_bounds",
    "history_pagination_invalid",
    "history_same_millisecond_order",
    "isolation_same_tenant_read",
    "isolation_same_tenant_list",
    "isolation_cross_tenant_read_equivalence",
    "isolation_cross_tenant_counts",
    "isolation_account_switch",
    "fault_slow_body_timeout",
    "fault_connection_refused",
    "fault_downstream_mapping",
    "fault_recovery_retry",
    "restart_persistence",
)

MUTATION_NAMES = (
    "allow_anonymous",
    "allow_admin",
    "allow_regular_user",
    "invalid_multiplier_persists",
    "entry_rejection_calls_downstream",
    "timeout_no_failure_history",
    "connection_refused_maps_504",
    "same_tenant_read_allowed",
    "same_tenant_list_leaks",
    "cross_tenant_response_differs",
    "cross_tenant_count_leaks",
    "pagination_out_of_range_returns_data",
    "pagination_sort_reversed",
    "pagination_invalid_accepted",
    "list_includes_result",
    "failure_detail_includes_result",
    "uuid_format_not_400",
    "downstream_500_mis_mapped",
    "recovery_retry_no_new_record",
    "restart_loses_history",
    "multiplier_calculation_wrong",
    "default_multiplier_wrong",
)

# 每个变异必须命中的检查 ID（精确集合）。
MUTATION_EXPECTATIONS = {
    "allow_anonymous": ("auth_anonymous_401",),
    "allow_admin": ("auth_system_admin_403", "auth_tenant_admin_403"),
    "allow_regular_user": ("auth_regular_user_403",),
    "invalid_multiplier_persists": ("entry_invalid_multiplier_rejected",),
    "entry_rejection_calls_downstream": (
        "entry_invalid_multiplier_rejected",
        "entry_other_validation_rejected",
    ),
    "timeout_no_failure_history": ("fault_slow_body_timeout",),
    "connection_refused_maps_504": (
        "fault_connection_refused",
        "fault_recovery_retry",
    ),
    "same_tenant_read_allowed": ("isolation_same_tenant_read",),
    "same_tenant_list_leaks": ("isolation_same_tenant_list",),
    "cross_tenant_response_differs": ("isolation_cross_tenant_read_equivalence",),
    "cross_tenant_count_leaks": (
        "isolation_cross_tenant_counts",
        "isolation_account_switch",
    ),
    "pagination_out_of_range_returns_data": ("history_pagination_bounds",),
    "pagination_sort_reversed": ("history_same_millisecond_order",),
    "pagination_invalid_accepted": ("history_pagination_invalid",),
    "list_includes_result": ("history_success_semantics",),
    "failure_detail_includes_result": ("history_failure_semantics",),
    "uuid_format_not_400": ("history_uuid_detail_rules",),
    "downstream_500_mis_mapped": ("fault_downstream_mapping",),
    "recovery_retry_no_new_record": ("fault_recovery_retry",),
    "restart_loses_history": ("restart_persistence",),
    "multiplier_calculation_wrong": ("run_multiplier_1_25_values",),
    "default_multiplier_wrong": ("run_multiplier_1_0_values",),
}

MUTATION_DESCRIPTIONS = {
    "allow_anonymous": "匿名/失效令牌被当作租户 T1 工程师 A 放行。",
    "allow_admin": "系统管理员与租户管理员被当作工程师放行。",
    "allow_regular_user": "普通用户被当作工程师放行。",
    "invalid_multiplier_persists": "非法倍率在入口被拒但仍写入一条失败历史。",
    "entry_rejection_calls_downstream": "入口校验拒绝前仍调用一次下游求解。",
    "timeout_no_failure_history": "慢正文超时返回 504 但不写失败历史。",
    "connection_refused_maps_504": "下游连接被拒误映射为 504 SIMULATION_TIMEOUT。",
    "same_tenant_read_allowed": "同租户工程师 B 可读取 A 的成功详情（200）。",
    "same_tenant_list_leaks": "列表只按租户过滤、未限制 userId，同租户互相可见。",
    "cross_tenant_response_differs": "异租户读 A 记录与读不存在记录的 404 提示不一致。",
    "cross_tenant_count_leaks": "异租户 C 的列表未按租户隔离，返回其他租户记录。",
    "pagination_out_of_range_returns_data": "越界页返回首页数据而非空数组。",
    "pagination_sort_reversed": "历史排序改为升序（同毫秒 runId 非降序）。",
    "pagination_invalid_accepted": "非法分页参数被静默接受（200）。",
    "list_includes_result": "成功记录的列表摘要包含 result 字段。",
    "failure_detail_includes_result": "失败详情包含 result 字段。",
    "uuid_format_not_400": "非标准 UUID 详情路径返回 404 而非 400 INVALID_INPUT。",
    "downstream_500_mis_mapped": "下游 500 被透传为 500 而非 502 SIMULATION_BAD_RESPONSE。",
    "recovery_retry_no_new_record": "失败后恢复重试成功，但不新增成功历史记录。",
    "restart_loses_history": "重启后丢失已持久化的历史。",
    "multiplier_calculation_wrong": "求解端忽略倍率，始终按 1.0 计算数值。",
    "default_multiplier_wrong": "省略 loadFactor 时错误地按 0.5 计算与回显。",
}

# ---------------------------------------------------------------------------
# 基础工具
# ---------------------------------------------------------------------------

_UNSET = object()


def _now_iso():
    now = datetime.now(timezone.utc)
    return now.strftime("%Y-%m-%dT%H:%M:%S.") + "%03dZ" % (now.microsecond // 1000)


def _error_payload(code, message=None):
    return {"error": {"code": code, "message": message if message is not None else ERROR_MESSAGES.get(code, code)}}


def _is_finite_number(value):
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
    )


def _is_json_content_type(content_type):
    if not content_type:
        return False
    media = content_type.split(";", 1)[0].strip().lower()
    return media == "application/json"


def _parse_json_strict(raw):
    """严格的单个 JSON 文本：拒绝重复键、非有限常量与尾随内容。"""

    def no_duplicates(pairs):
        obj = {}
        for key, value in pairs:
            if key in obj:
                raise ValueError("duplicate key: %r" % (key,))
            obj[key] = value
        return obj

    def reject_constant(text):
        raise ValueError("non-finite constant: %s" % text)

    text = raw.decode("utf-8") if isinstance(raw, (bytes, bytearray)) else raw
    return json.loads(text, object_pairs_hook=no_duplicates, parse_constant=reject_constant)


def _raw_http_call(base_url, method, path, *, token=None, json_body=_UNSET,
                   raw_body=None, content_type="application/json", timeout=15.0):
    """最小 HTTP 客户端（仅标准库；不读取代理环境变量）。返回 (status, payload)。"""
    parts = urlsplit(base_url)
    scheme = parts.scheme.lower() or "http"
    host = parts.hostname
    if not host or scheme not in ("http", "https"):
        raise ValueError("invalid base url: %r" % (base_url,))
    port = parts.port or (443 if scheme == "https" else 80)
    target = parts.path.rstrip("/") + path
    headers = {"Connection": "close"}
    body = None
    if json_body is not _UNSET:
        body = json.dumps(json_body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = content_type
    elif raw_body is not None:
        body = raw_body.encode("utf-8") if isinstance(raw_body, str) else raw_body
        headers["Content-Type"] = content_type
    if token is not None:
        headers["Authorization"] = "Bearer " + token
    connection_class = (
        http.client.HTTPSConnection if scheme == "https" else http.client.HTTPConnection
    )
    connection = connection_class(host, port, timeout=timeout)
    try:
        connection.request(method, target, body=body, headers=headers)
        response = connection.getresponse()
        status = response.status
        raw = response.read()
    finally:
        connection.close()
    text = raw.decode("utf-8", "replace")
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        payload = text
    return status, payload


# ---------------------------------------------------------------------------
# 下游求解替身（合成）
# ---------------------------------------------------------------------------


class _DownstreamState:
    def __init__(self, mutation, slow_delay):
        self.mutation = mutation
        self.slow_delay = slow_delay
        self._lock = threading.Lock()
        self._mode = "success"
        self._calls = 0

    def note_call(self):
        with self._lock:
            self._calls += 1

    def get_calls(self):
        with self._lock:
            return self._calls

    def get_mode(self):
        with self._lock:
            return self._mode

    def set_mode(self, mode):
        if mode not in DOWNSTREAM_MODES:
            raise ValueError("未知下游模式: %r" % (mode,))
        with self._lock:
            self._mode = mode

    def success_payload(self, case_id, factor):
        effective = 1.0 if self.mutation == "multiplier_calculation_wrong" else factor
        voltage, loading = NUMERIC_TABLE.get(effective, NUMERIC_TABLE[1.0])
        return {
            "caseId": case_id,
            "converged": True,
            "buses": [
                {"id": "BUS-SLACK", "voltagePu": 1.0},
                {"id": "BUS-LOAD", "voltagePu": voltage},
            ],
            "lines": [{"id": "LINE-1", "loadingPercent": loading}],
        }


class _DownstreamHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, fmt, *args):  # noqa: A003 - silence request logging
        return

    def _send_json(self, status, payload):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass

    def do_POST(self):  # noqa: N802 - BaseHTTPRequestHandler API
        state = self.server.state
        try:
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(length) if length > 0 else b""
            try:
                body = json.loads(raw.decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                body = {}
            if not isinstance(body, dict):
                body = {}
            state.note_call()
            mode = state.get_mode()
            case_id = body.get("caseId") if isinstance(body.get("caseId"), str) else CASE_ID
            try:
                factor = float(body.get("loadFactor", 1.0))
            except (TypeError, ValueError):
                factor = 1.0

            if mode == "slow_body":
                payload = state.success_payload(case_id, factor)
                data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                try:
                    self.wfile.flush()
                    time.sleep(state.slow_delay)
                    self.wfile.write(data)
                    self.wfile.flush()
                except (BrokenPipeError, ConnectionResetError, OSError):
                    pass
                return

            if mode == "success":
                self._send_json(200, state.success_payload(case_id, factor))
            elif mode == "invalid_body":
                self._send_json(
                    200,
                    {
                        "caseId": case_id,
                        "converged": False,
                        "buses": [
                            {"id": "BUS-SLACK", "voltagePu": 1.0},
                            {"id": "BUS-LOAD", "voltagePu": 1.0},
                        ],
                        "lines": [{"id": "LINE-1", "loadingPercent": 0.0}],
                    },
                )
            elif mode == "error_422":
                self._send_json(422, _error_payload("NOT_CONVERGED", "仿真未收敛"))
            elif mode == "error_502":
                self._send_json(502, _error_payload("UPSTREAM_BAD_GATEWAY", "bad gateway"))
            elif mode == "error_500":
                self._send_json(500, _error_payload("INTERNAL_ERROR", "internal error"))
            elif mode == "error_503":
                self._send_json(503, _error_payload("SIMULATION_UNAVAILABLE", "service unavailable"))
            elif mode == "error_504":
                self._send_json(504, _error_payload("UPSTREAM_TIMEOUT", "gateway timeout"))
            else:
                self._send_json(500, _error_payload("INTERNAL_ERROR", "unknown downstream mode"))
        except (BrokenPipeError, ConnectionResetError):
            pass


class _DownstreamServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, address, state):
        self.state = state
        super().__init__(address, _DownstreamHandler)


# ---------------------------------------------------------------------------
# SUT（合成参考桩）状态与 HTTP
# ---------------------------------------------------------------------------


class _Runtime:
    def __init__(self, mutation):
        self.mutation = mutation
        self.downstream_port = None
        self.connect_timeout = SYNTHETIC_CONNECT_TIMEOUT
        self.total_timeout = SYNTHETIC_TOTAL_TIMEOUT


class _App:
    """参考桩业务逻辑：鉴权、入口校验、下游调用、历史持久化与投影。"""

    def __init__(self, runtime, store_path, load_existing=True):
        self.runtime = runtime
        self.mutation = runtime.mutation
        self.store_path = Path(store_path)
        self._lock = threading.RLock()
        self.records = []
        if load_existing and self.store_path.exists():
            try:
                loaded = json.loads(self.store_path.read_text(encoding="utf-8"))
                if isinstance(loaded, list):
                    self.records = loaded
            except (OSError, ValueError):
                self.records = []

    # -- persistence --------------------------------------------------------
    def _save_locked(self):
        self.store_path.parent.mkdir(parents=True, exist_ok=True)
        temporary = self.store_path.with_name(self.store_path.name + ".tmp")
        temporary.write_text(
            json.dumps(self.records, ensure_ascii=False), encoding="utf-8"
        )
        os.replace(temporary, self.store_path)

    def _append(self, record):
        with self._lock:
            self.records.append(record)
            self._save_locked()

    def seed(self, identity, specs):
        prepared = []
        for spec in specs:
            status = spec.get("status", "SUCCESS")
            record = {
                "runId": spec["runId"],
                "tenantId": identity["tenantId"],
                "userId": identity["userId"],
                "caseId": spec.get("caseId", CASE_ID),
                "loadFactor": float(spec.get("loadFactor", 1.0)),
                "createdAt": spec["createdAt"],
                "status": status,
            }
            if status == "SUCCESS":
                if "result" not in spec:
                    raise ValueError("SUCCESS 种子必须提供 result")
                record["result"] = spec["result"]
            else:
                record["errorCode"] = spec.get("errorCode", status)
            prepared.append(record)
        with self._lock:
            self.records.extend(prepared)
            self._save_locked()

    # -- auth ---------------------------------------------------------------
    def _authorize(self, authorization):
        token = None
        if authorization:
            parts = authorization.split(None, 1)
            if len(parts) == 2 and parts[0].lower() == "bearer":
                token = parts[1].strip()
        role = TOKEN_TO_ROLE.get(token)
        if role is None:
            if self.mutation == "allow_anonymous":
                role = "A"
            else:
                return None, self._err(401, "UNAUTHORIZED")
        identity = dict(IDENTITIES[role])
        if identity["role"] != "SIMULATION_ENGINEER":
            allowed = (
                self.mutation == "allow_admin"
                and identity["role"] in ("SYSTEM_ADMIN", "TENANT_ADMIN")
            ) or (
                self.mutation == "allow_regular_user" and identity["role"] == "USER"
            )
            if not allowed:
                return None, self._err(403, "FORBIDDEN")
            identity["role"] = "SIMULATION_ENGINEER"
            identity["tenantId"] = "tenant-1"
        return identity, None

    @staticmethod
    def _err(status, code, message=None):
        return status, _error_payload(code, message)

    def _entry_reject(self, identity, status, code, *, case_hint=None,
                      load_factor_failure=False):
        if self.mutation == "invalid_multiplier_persists" and load_factor_failure:
            self._append(
                {
                    "runId": str(uuid.uuid4()),
                    "tenantId": identity["tenantId"],
                    "userId": identity["userId"],
                    "caseId": CASE_ID,
                    "loadFactor": 1.0,
                    "createdAt": _now_iso(),
                    "status": "INVALID_INPUT",
                    "errorCode": "INVALID_INPUT",
                }
            )
        if self.mutation == "entry_rejection_calls_downstream":
            hint = case_hint if isinstance(case_hint, str) and case_hint.strip() else CASE_ID
            self._call_downstream_quietly(hint, 1.0)
        return self._err(status, code)

    # -- downstream call ----------------------------------------------------
    def _call_downstream(self, payload):
        """调用下游；返回 {kind: response|timeout|unavailable|bad_response, ...}。"""
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        port = self.runtime.downstream_port
        start = time.monotonic()
        connection = http.client.HTTPConnection(
            "127.0.0.1", port, timeout=self.runtime.connect_timeout
        )
        try:
            connection.connect()
            remaining = self.runtime.total_timeout - (time.monotonic() - start)
            if remaining <= 0:
                raise TimeoutError("total timeout")
            if connection.sock is not None:
                connection.sock.settimeout(max(remaining, 0.001))
            connection.request(
                "POST",
                "/simulate",
                body=data,
                headers={"Content-Type": "application/json", "Connection": "close"},
            )
            remaining = self.runtime.total_timeout - (time.monotonic() - start)
            if remaining <= 0:
                raise TimeoutError("total timeout")
            if connection.sock is not None:
                connection.sock.settimeout(max(remaining, 0.001))
            response = connection.getresponse()
            remaining = self.runtime.total_timeout - (time.monotonic() - start)
            if remaining <= 0:
                raise TimeoutError("total timeout")
            if connection.sock is not None:
                connection.sock.settimeout(max(remaining, 0.001))
            body = response.read()
            return {"kind": "response", "status": response.status, "body": body}
        except TimeoutError:
            return {"kind": "timeout"}
        except ConnectionRefusedError:
            return {"kind": "unavailable"}
        except OSError:
            return {"kind": "unavailable"}
        except http.client.HTTPException:
            return {"kind": "bad_response"}
        finally:
            connection.close()

    def _call_downstream_quietly(self, case_id, factor):
        try:
            self._call_downstream({"caseId": case_id, "loadFactor": factor})
        except Exception:  # noqa: BLE001 - 变异仅观测“是否发起调用”
            pass

    # -- downstream body handling ------------------------------------------
    @staticmethod
    def _downstream_error_code(body):
        try:
            parsed = json.loads(body.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return None
        if isinstance(parsed, dict) and isinstance(parsed.get("error"), dict):
            code = parsed["error"].get("code")
            return code if isinstance(code, str) else None
        return None

    @staticmethod
    def _validated_success_parts(case_id, body):
        """结构校验（不比较数值表）；失败返回 None。

        内部成功体严格只有 caseId/converged/buses/lines；对象按 ID 匹配、
        数量固定、不得重复或出现非有限值。数值正确性由端到端检查负责。
        """
        try:
            parsed = json.loads(body.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return None
        if not isinstance(parsed, dict):
            return None
        if set(parsed) != {"caseId", "converged", "buses", "lines"}:
            return None
        if parsed.get("caseId") != case_id or parsed.get("converged") is not True:
            return None
        buses = parsed.get("buses")
        if not isinstance(buses, list) or len(buses) != 2:
            return None
        seen_buses = set()
        for bus in buses:
            if not isinstance(bus, dict) or set(bus) != {"id", "voltagePu"}:
                return None
            bus_id = bus["id"]
            if bus_id not in ("BUS-SLACK", "BUS-LOAD") or bus_id in seen_buses:
                return None
            if not _is_finite_number(bus["voltagePu"]):
                return None
            seen_buses.add(bus_id)
        if seen_buses != {"BUS-SLACK", "BUS-LOAD"}:
            return None
        lines = parsed.get("lines")
        if not isinstance(lines, list) or len(lines) != 1:
            return None
        line = lines[0]
        if (
            not isinstance(line, dict)
            or set(line) != {"id", "loadingPercent"}
            or line["id"] != "LINE-1"
            or not _is_finite_number(line["loadingPercent"])
        ):
            return None
        return buses, lines

    def _finish_failure(self, identity, run_id, case_id, load_factor, created_at,
                        http_status, code):
        record = {
            "runId": run_id,
            "tenantId": identity["tenantId"],
            "userId": identity["userId"],
            "caseId": case_id,
            "loadFactor": load_factor,
            "createdAt": created_at,
            "status": code,
            "errorCode": code,
        }
        self._append(record)
        return self._err(http_status, code)

    # -- POST /api/simulation/run ------------------------------------------
    def handle_post(self, authorization, content_type, raw):
        identity, auth_error = self._authorize(authorization)
        if auth_error is not None:
            return auth_error
        if not _is_json_content_type(content_type):
            return self._entry_reject(identity, 415, "UNSUPPORTED_MEDIA_TYPE")
        if len(raw) > MAX_BODY_BYTES:
            return self._entry_reject(identity, 413, "PAYLOAD_TOO_LARGE")
        try:
            body = _parse_json_strict(raw)
        except ValueError:
            return self._entry_reject(identity, 400, "INVALID_INPUT")
        if not isinstance(body, dict):
            return self._entry_reject(identity, 400, "INVALID_INPUT")

        case_hint = body.get("caseId") if isinstance(body.get("caseId"), str) else None
        if any(key not in ("caseId", "loadFactor") for key in body):
            return self._entry_reject(
                identity, 400, "INVALID_INPUT", case_hint=case_hint
            )
        if "caseId" not in body:
            return self._entry_reject(identity, 400, "INVALID_INPUT")
        case_id = body["caseId"]
        if (
            not isinstance(case_id, str)
            or not case_id.strip()
            or case_id != case_id.strip()
        ):
            return self._entry_reject(identity, 400, "INVALID_INPUT")
        if case_id != CASE_ID:
            return self._entry_reject(
                identity, 404, "UNKNOWN_CASE", case_hint=case_id
            )

        explicit_factor = "loadFactor" in body
        if explicit_factor:
            value = body["loadFactor"]
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
                or value < 0.5
                or value > 1.5
            ):
                return self._entry_reject(
                    identity, 400, "INVALID_INPUT", load_factor_failure=True
                )
            effective = float(value)
        else:
            effective = 0.5 if self.mutation == "default_multiplier_wrong" else 1.0

        # 受理：先生成 runId 与 UTC 受理时间，再调用下游；无幂等去重、不自动重试。
        run_id = str(uuid.uuid4())
        created_at = _now_iso()
        downstream_payload = {"caseId": case_id}
        if explicit_factor or self.mutation == "default_multiplier_wrong":
            downstream_payload["loadFactor"] = effective
        outcome = self._call_downstream(downstream_payload)
        kind = outcome["kind"]

        if kind == "timeout":
            if self.mutation == "timeout_no_failure_history":
                return self._err(504, "SIMULATION_TIMEOUT")
            return self._finish_failure(
                identity, run_id, case_id, effective, created_at,
                504, "SIMULATION_TIMEOUT",
            )
        if kind == "unavailable":
            if self.mutation == "connection_refused_maps_504":
                return self._finish_failure(
                    identity, run_id, case_id, effective, created_at,
                    504, "SIMULATION_TIMEOUT",
                )
            return self._finish_failure(
                identity, run_id, case_id, effective, created_at,
                503, "SIMULATION_UNAVAILABLE",
            )
        if kind == "bad_response":
            return self._finish_failure(
                identity, run_id, case_id, effective, created_at,
                502, "SIMULATION_BAD_RESPONSE",
            )

        downstream_status = outcome["status"]
        downstream_body = outcome["body"]
        if downstream_status == 200:
            parts = self._validated_success_parts(case_id, downstream_body)
            if parts is None:
                return self._finish_failure(
                    identity, run_id, case_id, effective, created_at,
                    502, "SIMULATION_BAD_RESPONSE",
                )
            buses, lines = parts
            result = {
                "runId": run_id,
                "caseId": case_id,
                "loadFactor": effective,
                "converged": True,
                "buses": buses,
                "lines": lines,
            }
            record = {
                "runId": run_id,
                "tenantId": identity["tenantId"],
                "userId": identity["userId"],
                "caseId": case_id,
                "loadFactor": effective,
                "createdAt": created_at,
                "status": "SUCCESS",
                "result": result,
            }
            with self._lock:
                skip = False
                if self.mutation == "recovery_retry_no_new_record":
                    skip = any(
                        item["tenantId"] == identity["tenantId"]
                        and item["userId"] == identity["userId"]
                        and item["status"] != "SUCCESS"
                        for item in self.records
                    )
                if not skip:
                    self.records.append(record)
                    self._save_locked()
            return 200, result

        if downstream_status == 500 and self.mutation == "downstream_500_mis_mapped":
            return self._finish_failure(
                identity, run_id, case_id, effective, created_at,
                500, "INTERNAL_ERROR",
            )
        if downstream_status == 503:
            return self._finish_failure(
                identity, run_id, case_id, effective, created_at,
                503, "SIMULATION_UNAVAILABLE",
            )
        controlled = {
            400: "INVALID_INPUT",
            404: "UNKNOWN_CASE",
            413: "PAYLOAD_TOO_LARGE",
            415: "UNSUPPORTED_MEDIA_TYPE",
            422: "NOT_CONVERGED",
        }
        if downstream_status in controlled:
            code = controlled[downstream_status]
            if self._downstream_error_code(downstream_body) == code:
                return self._finish_failure(
                    identity, run_id, case_id, effective, created_at,
                    downstream_status, code,
                )
            return self._finish_failure(
                identity, run_id, case_id, effective, created_at,
                502, "SIMULATION_BAD_RESPONSE",
            )
        # 500（非变异）、502、快速 504、其他未知状态或不匹配错误码。
        return self._finish_failure(
            identity, run_id, case_id, effective, created_at,
            502, "SIMULATION_BAD_RESPONSE",
        )

    # -- GET history --------------------------------------------------------
    def _visible_records(self, identity):
        with self._lock:
            records = list(self.records)
        if self.mutation == "same_tenant_list_leaks":
            return [r for r in records if r["tenantId"] == identity["tenantId"]]
        if (
            self.mutation == "cross_tenant_count_leaks"
            and identity["tenantId"] == "tenant-2"
        ):
            return records
        return [
            r
            for r in records
            if r["tenantId"] == identity["tenantId"]
            and r["userId"] == identity["userId"]
        ]

    def _handle_list(self, identity, query):
        params = parse_qs(query, keep_blank_values=True)

        def parse_integer(name, default):
            values = params.get(name)
            if not values:
                return default, True
            if len(values) != 1:
                return None, False
            try:
                return int(values[0]), True
            except (TypeError, ValueError):
                return None, False

        page, page_ok = parse_integer("page", 0)
        page_size, size_ok = parse_integer("pageSize", 20)
        valid = (
            page_ok
            and size_ok
            and page is not None
            and page_size is not None
            and page >= 0
            and 1 <= page_size <= 100
        )
        if not valid:
            if self.mutation == "pagination_invalid_accepted":
                if page is None or page < 0:
                    page = 0
                if page_size is None or page_size < 1 or page_size > 100:
                    page_size = 20
            else:
                return self._err(400, "INVALID_INPUT")

        filtered = self._visible_records(identity)
        filtered.sort(
            key=lambda r: (r["createdAt"], r["runId"]),
            reverse=self.mutation != "pagination_sort_reversed",
        )
        total = len(filtered)
        total_pages = (total + page_size - 1) // page_size if total else 0
        has_next = page < total_pages - 1
        start = page * page_size
        if (
            self.mutation == "pagination_out_of_range_returns_data"
            and page > 0
            and total > 0
            and start >= total
        ):
            page_items = filtered[:page_size]
        elif start < total:
            page_items = filtered[start:start + page_size]
        else:
            page_items = []

        data = []
        for record in page_items:
            item = {
                "runId": record["runId"],
                "caseId": record["caseId"],
                "loadFactor": record["loadFactor"],
                "createdAt": record["createdAt"],
                "status": record["status"],
            }
            if record["status"] != "SUCCESS":
                item["errorCode"] = record.get("errorCode", record["status"])
            elif self.mutation == "list_includes_result" and "result" in record:
                item["result"] = record["result"]
            data.append(item)
        return 200, {
            "data": data,
            "totalElements": total,
            "totalPages": total_pages,
            "hasNext": has_next,
        }

    def _handle_detail(self, identity, raw_id):
        if not UUID_RE.match(raw_id):
            if self.mutation == "uuid_format_not_400":
                return self._err(404, "HISTORY_NOT_FOUND")
            return self._err(400, "INVALID_INPUT")
        wanted = raw_id.lower()
        with self._lock:
            records = list(self.records)
        record = None
        for item in records:
            if item["runId"].lower() != wanted:
                continue
            if item["tenantId"] != identity["tenantId"]:
                continue
            if (
                item["userId"] != identity["userId"]
                and self.mutation != "same_tenant_read_allowed"
            ):
                continue
            record = item
            break
        if record is None:
            if self.mutation == "cross_tenant_response_differs":
                other_tenant_exists = any(
                    r["runId"].lower() == wanted
                    and r["tenantId"] != identity["tenantId"]
                    for r in records
                )
                if other_tenant_exists:
                    return self._err(
                        404, "HISTORY_NOT_FOUND", "历史记录不存在或无权访问"
                    )
            return self._err(404, "HISTORY_NOT_FOUND")

        detail = {
            "runId": record["runId"],
            "caseId": record["caseId"],
            "loadFactor": record["loadFactor"],
            "createdAt": record["createdAt"],
            "status": record["status"],
        }
        if record["status"] == "SUCCESS":
            detail["result"] = record.get("result")
        else:
            detail["errorCode"] = record.get("errorCode", record["status"])
            if self.mutation == "failure_detail_includes_result":
                detail["result"] = None
        return 200, detail

    def handle_get(self, authorization, path, query):
        identity, auth_error = self._authorize(authorization)
        if auth_error is not None:
            return auth_error
        if path == "/api/simulation/history":
            return self._handle_list(identity, query)
        prefix = "/api/simulation/history/"
        if path.startswith(prefix):
            raw_id = path[len(prefix):]
            if "/" in raw_id:
                return self._err(400, "INVALID_INPUT")
            return self._handle_detail(identity, raw_id)
        return self._err(404, "NOT_FOUND")


class _SutHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"

    def log_message(self, fmt, *args):  # noqa: A003 - silence request logging
        return

    def _send_json(self, status, payload):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass

    def _dispatch(self, method):
        app = self.server.app
        try:
            parsed = urlsplit(self.path)
            if method == "POST":
                try:
                    length = int(self.headers.get("Content-Length") or 0)
                except (TypeError, ValueError):
                    length = 0
                raw = self.rfile.read(length) if length > 0 else b""
                status, payload = app.handle_post(
                    self.headers.get("Authorization"),
                    self.headers.get("Content-Type"),
                    raw,
                )
            else:
                status, payload = app.handle_get(
                    self.headers.get("Authorization"), parsed.path, parsed.query
                )
        except Exception:  # noqa: BLE001 - 兜底为平台安全错误，避免泄漏堆栈
            traceback.print_exc()
            status, payload = 500, _error_payload("GENERAL", "平台内部错误")
        self._send_json(status, payload)

    def do_POST(self):  # noqa: N802
        self._dispatch("POST")

    def do_GET(self):  # noqa: N802
        self._dispatch("GET")


class _SutServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, address, app):
        self.app = app
        super().__init__(address, _SutHandler)


def _stop_http_server(server, thread):
    if server is None:
        return
    try:
        server.shutdown()
    except Exception:  # noqa: BLE001
        pass
    try:
        server.server_close()
    except Exception:  # noqa: BLE001
        pass
    if thread is not None:
        thread.join(timeout=3.0)


# ---------------------------------------------------------------------------
# 合成环境（公开 API）
# ---------------------------------------------------------------------------


class SyntheticEnvironment:
    """in-process 回环环境：参考桩 + 可注入故障的下游求解替身。

    仅绑定 127.0.0.1，不访问外网；每次实例化使用独立临时存储，关闭即清理。
    """

    def __init__(self, mutation=None):
        if mutation is not None and mutation not in MUTATION_EXPECTATIONS:
            raise ValueError("未知变异: %r" % (mutation,))
        self.mutation = mutation
        self.tokens = dict(TOKENS)
        self._tmpdir = tempfile.mkdtemp(prefix="int-harness-")
        self._store_path = Path(self._tmpdir) / "history.json"
        self._runtime = _Runtime(mutation)
        self._downstream_state = _DownstreamState(mutation, SYNTHETIC_SLOW_BODY_DELAY)
        self._downstream_server = None
        self._downstream_thread = None
        self._downstream_port = None
        self._sut_server = None
        self._sut_thread = None
        self._sut_port = None
        self._app = None

    # -- lifecycle ----------------------------------------------------------
    def start(self):
        self._start_downstream(0)
        self._start_sut(0, load_existing=True)
        return self

    def close(self):
        try:
            self._stop_sut()
        finally:
            try:
                self._stop_downstream()
            finally:
                shutil.rmtree(self._tmpdir, ignore_errors=True)

    def _start_downstream(self, port):
        try:
            server = _DownstreamServer(("127.0.0.1", port or 0), self._downstream_state)
        except OSError:
            server = _DownstreamServer(("127.0.0.1", 0), self._downstream_state)
        thread = threading.Thread(
            target=server.serve_forever, kwargs={"poll_interval": 0.005}, daemon=True
        )
        thread.start()
        self._downstream_server = server
        self._downstream_thread = thread
        self._downstream_port = server.server_address[1]
        self._runtime.downstream_port = self._downstream_port

    def _stop_downstream(self):
        _stop_http_server(self._downstream_server, self._downstream_thread)
        self._downstream_server = None
        self._downstream_thread = None

    def _start_sut(self, port, load_existing):
        app = _App(self._runtime, self._store_path, load_existing=load_existing)
        try:
            server = _SutServer(("127.0.0.1", port or 0), app)
        except OSError:
            server = _SutServer(("127.0.0.1", 0), app)
        thread = threading.Thread(
            target=server.serve_forever, kwargs={"poll_interval": 0.005}, daemon=True
        )
        thread.start()
        self._sut_server = server
        self._sut_thread = thread
        self._sut_port = server.server_address[1]
        self._app = app

    def _stop_sut(self):
        _stop_http_server(self._sut_server, self._sut_thread)
        self._sut_server = None
        self._sut_thread = None
        self._app = None

    # -- public controls ----------------------------------------------------
    @property
    def base_url(self):
        if self._sut_port is None:
            raise RuntimeError("SyntheticEnvironment 尚未 start()")
        return "http://127.0.0.1:%d" % self._sut_port

    @property
    def downstream_calls(self):
        return self._downstream_state.get_calls()

    def set_downstream_mode(self, mode):
        self._downstream_state.set_mode(mode)

    def stop_downstream(self):
        self._stop_downstream()

    def start_downstream(self):
        if self._downstream_server is not None:
            return
        self._start_downstream(self._downstream_port)
        if self._sut_server is not None and self._app is not None:
            self._app.runtime.downstream_port = self._downstream_port

    def restart_sut(self):
        old_port = self._sut_port
        self._stop_sut()
        self._start_sut(
            old_port or 0,
            load_existing=self.mutation != "restart_loses_history",
        )

    def seed(self, role, records):
        if role not in IDENTITIES:
            raise ValueError("未知角色: %r" % (role,))
        if self._app is None:
            raise RuntimeError("SyntheticEnvironment 尚未 start()")
        self._app.seed(IDENTITIES[role], records)


# ---------------------------------------------------------------------------
# 检查框架
# ---------------------------------------------------------------------------


class CheckFailure(AssertionError):
    """检查项业务断言失败（合成/真实模式均记为“失败”）。"""


class CheckBlocked(Exception):
    """检查项在当前模式/环境下无法完成（记为“阻塞”，不计通过）。"""


def _expect(condition, message):
    if not condition:
        raise CheckFailure(message)


def _error_code(payload):
    if isinstance(payload, dict) and isinstance(payload.get("error"), dict):
        code = payload["error"].get("code")
        return code if isinstance(code, str) else None
    return None


def _not_found_signature(status, payload):
    if not isinstance(payload, dict) or not isinstance(payload.get("error"), dict):
        return status, None, None
    return status, payload["error"].get("code"), payload["error"].get("message")


class _SyntheticContext:
    synthetic = True

    def __init__(self, env):
        self.env = env

    def request(self, method, path, *, role=None, token=_UNSET, json_body=_UNSET,
                raw_body=None, content_type="application/json"):
        if token is _UNSET:
            actual_token = TOKENS[role] if role else None
        else:
            actual_token = token
        try:
            return _raw_http_call(
                self.env.base_url,
                method,
                path,
                token=actual_token,
                json_body=json_body,
                raw_body=raw_body,
                content_type=content_type,
            )
        except (OSError, http.client.HTTPException) as exc:
            raise CheckFailure("请求 %s %s 失败: %s" % (method, path, exc))

    def downstream_calls(self):
        return self.env.downstream_calls

    def set_downstream(self, mode):
        self.env.set_downstream_mode(mode)

    def stop_downstream(self):
        self.env.stop_downstream()

    def start_downstream(self):
        self.env.start_downstream()

    def restart(self):
        self.env.restart_sut()

    def seed(self, role, records):
        self.env.seed(role, records)


class _RealContext:
    synthetic = False

    def __init__(self, base_url, tokens):
        self.base_url = base_url.rstrip("/")
        self.tokens = tokens

    def request(self, method, path, *, role=None, token=_UNSET, json_body=_UNSET,
                raw_body=None, content_type="application/json"):
        if token is _UNSET:
            actual_token = self.tokens.get(role) if role else None
        else:
            actual_token = token
        try:
            return _raw_http_call(
                self.base_url,
                method,
                path,
                token=actual_token,
                json_body=json_body,
                raw_body=raw_body,
                content_type=content_type,
                timeout=15.0,
            )
        except (OSError, http.client.HTTPException) as exc:
            raise CheckBlocked("真实目标请求失败（环境不可用）: %s" % exc)

    def downstream_calls(self):
        raise CheckBlocked(
            "真实模式无法观测下游调用计数（需隔离实例/外部探针核对“拒绝不调下游”）"
        )

    def set_downstream(self, mode):
        raise CheckBlocked("真实模式不注入下游故障；需在隔离实例外置故障注入后另测")

    def stop_downstream(self):
        raise CheckBlocked("真实模式不停启下游服务；需在隔离实例外置停服/恢复")

    def start_downstream(self):
        raise CheckBlocked("真实模式不停启下游服务；需在隔离实例外置停服/恢复")

    def restart(self):
        raise CheckBlocked("真实模式不重启被测服务；重启持久化需环境侧重启后核查")

    def seed(self, role, records):
        raise CheckBlocked("真实模式不能注入固定同毫秒数据集")


# -- 通用请求助手 -----------------------------------------------------------


def _post_run(ctx, role, load_factor=_UNSET):
    body = {"caseId": CASE_ID}
    if load_factor is not _UNSET:
        body["loadFactor"] = load_factor
    return ctx.request("POST", "/api/simulation/run", role=role, json_body=body)


def _list(ctx, role, page=None, page_size=None):
    params = []
    if page is not None:
        params.append("page=%d" % page)
    if page_size is not None:
        params.append("pageSize=%d" % page_size)
    path = "/api/simulation/history"
    if params:
        path += "?" + "&".join(params)
    return ctx.request("GET", path, role=role)


def _detail(ctx, role, run_id):
    return ctx.request("GET", "/api/simulation/history/" + run_id, role=role)


def _total(ctx, role):
    status, listing = _list(ctx, role, page=0, page_size=100)
    _expect(status == 200, "%s 历史列表应返回 200，实际 %s" % (role, status))
    _expect(isinstance(listing, dict), "历史列表响应不是 JSON 对象")
    return listing.get("totalElements")


def _assert_error(status, payload, expected_status, expected_code, label):
    _expect(
        status == expected_status,
        "%s 应返回 %s，实际 %s" % (label, expected_status, status),
    )
    _expect(
        _error_code(payload) == expected_code,
        "%s 错误码应为 %s，实际 %r" % (label, expected_code, _error_code(payload)),
    )


def _assert_success_values(payload, factor):
    """按独立数值表核对成功响应，并校验严格公开键集。"""
    _expect(isinstance(payload, dict), "成功响应不是 JSON 对象")
    _expect(
        set(payload) == {"runId", "caseId", "loadFactor", "converged", "buses", "lines"},
        "成功响应顶层键集不符: %r" % (sorted(payload),),
    )
    _expect(
        isinstance(payload["runId"], str) and UUID_RE.match(payload["runId"]) is not None,
        "runId 不是标准 UUID: %r" % (payload.get("runId"),),
    )
    _expect(payload["caseId"] == CASE_ID, "caseId 回显不符")
    _expect(
        _is_finite_number(payload["loadFactor"]) and payload["loadFactor"] == factor,
        "loadFactor 应为 %r，实际 %r" % (factor, payload["loadFactor"]),
    )
    _expect(payload["converged"] is True, "converged 应为 true")
    voltage, loading = NUMERIC_TABLE[factor]

    buses = payload["buses"]
    _expect(isinstance(buses, list) and len(buses) == 2, "buses 应恰有 2 项")
    bus_map = {}
    for bus in buses:
        _expect(
            isinstance(bus, dict) and set(bus) == {"id", "voltagePu"},
            "bus 项键集不符: %r" % (bus,),
        )
        _expect(
            _is_finite_number(bus["voltagePu"]), "bus 电压不是有限数值"
        )
        bus_map[bus["id"]] = bus["voltagePu"]
    _expect(set(bus_map) == {"BUS-SLACK", "BUS-LOAD"}, "bus ID 集合不符")
    _expect(abs(bus_map["BUS-SLACK"] - 1.0) <= VOLTAGE_TOLERANCE, "BUS-SLACK 应恒为 1.0")
    _expect(
        abs(bus_map["BUS-LOAD"] - voltage) <= VOLTAGE_TOLERANCE,
        "BUS-LOAD=%.16g 超出容差（倍率 %r，期望 %.16g）"
        % (bus_map["BUS-LOAD"], factor, voltage),
    )

    lines = payload["lines"]
    _expect(isinstance(lines, list) and len(lines) == 1, "lines 应恰有 1 项")
    line = lines[0]
    _expect(
        isinstance(line, dict) and set(line) == {"id", "loadingPercent"},
        "line 项键集不符: %r" % (line,),
    )
    _expect(line["id"] == "LINE-1", "line ID 应为 LINE-1")
    _expect(_is_finite_number(line["loadingPercent"]), "线路负载率不是有限数值")
    _expect(
        abs(line["loadingPercent"] - loading) <= LOADING_TOLERANCE,
        "LINE-1=%.16g 超出容差（倍率 %r，期望 %.16g）"
        % (line["loadingPercent"], factor, loading),
    )


# -- 25 个检查 ---------------------------------------------------------------


def _check_role_forbidden(ctx, role):
    # 真实模式无下游观测能力，此处即阻塞（不能只验证状态码就记通过）。
    ctx.downstream_calls()
    valid = {"caseId": CASE_ID, "loadFactor": 1.0}
    status, run = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)
    before_total = _total(ctx, "A")
    calls_mark = ctx.downstream_calls()
    responses = [
        ("POST", ctx.request("POST", "/api/simulation/run", role=role, json_body=valid)),
        ("GET list", ctx.request("GET", "/api/simulation/history", role=role)),
        ("GET detail", _detail(ctx, role, run["runId"])),
    ]
    for label, (status, _payload) in responses:
        _expect(status == 403, "%s 应返回 403，实际 %s" % (label, status))
    _expect(
        ctx.downstream_calls() == calls_mark,
        "拒绝访问不得调用下游（调用数 %s -> %s）" % (calls_mark, ctx.downstream_calls()),
    )
    _expect(
        _total(ctx, "A") == before_total,
        "拒绝访问不得写入历史（%s -> %s）" % (before_total, _total(ctx, "A")),
    )


def _check_auth_anonymous_401(ctx):
    # 真实模式无下游观测能力，此处即阻塞（不能只验证状态码就记通过）。
    ctx.downstream_calls()
    valid = {"caseId": CASE_ID, "loadFactor": 1.0}
    status, run = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)
    before_total = _total(ctx, "A")
    calls_mark = ctx.downstream_calls()
    responses = [
        ("匿名 POST", ctx.request("POST", "/api/simulation/run", json_body=valid)),
        ("匿名列表", ctx.request("GET", "/api/simulation/history")),
        ("匿名详情", ctx.request("GET", "/api/simulation/history/" + run["runId"])),
        (
            "失效令牌 POST",
            ctx.request(
                "POST", "/api/simulation/run",
                token="expired-or-unknown-token", json_body=valid,
            ),
        ),
    ]
    for label, (status, _payload) in responses:
        _expect(status == 401, "%s 应返回 401，实际 %s" % (label, status))
    _expect(
        ctx.downstream_calls() == calls_mark,
        "匿名/失效令牌不得调用下游",
    )
    _expect(_total(ctx, "A") == before_total, "匿名/失效令牌不得写入历史")


def _check_auth_system_admin_403(ctx):
    _check_role_forbidden(ctx, "system_admin")


def _check_auth_tenant_admin_403(ctx):
    _check_role_forbidden(ctx, "tenant_admin")


def _check_auth_regular_user_403(ctx):
    _check_role_forbidden(ctx, "user")


def _check_auth_engineer_allowed(ctx):
    for role in ("A", "B", "C"):
        status, run = _post_run(ctx, role, 1.0)
        _expect(status == 200, "%s 作为本租户工程师应可运行，实际 %s" % (role, status))
        _expect(
            isinstance(run, dict) and isinstance(run.get("runId"), str),
            "%s 成功响应缺少 runId" % role,
        )
        status, detail = _detail(ctx, role, run["runId"])
        _expect(status == 200, "%s 应可读取本人详情，实际 %s" % (role, status))
        _expect(
            isinstance(detail, dict) and detail.get("runId") == run["runId"],
            "%s 详情 runId 不符" % role,
        )
        status, listing = _list(ctx, role, page=0, page_size=100)
        _expect(status == 200, "%s 应可读取本人列表，实际 %s" % (role, status))
        ids = {
            item.get("runId")
            for item in (listing.get("data") or [])
            if isinstance(item, dict)
        }
        _expect(run["runId"] in ids, "%s 的列表应包含本人刚创建的记录" % role)


def _check_entry_invalid_multiplier_rejected(ctx):
    calls_before = ctx.downstream_calls()
    total_before = _total(ctx, "A")
    invalid_values = [0.49999, 1.50001, 0, 2, -1, None, "1.0", True, False]
    for value in invalid_values:
        status, payload = _post_run(ctx, "A", value)
        _assert_error(status, payload, 400, "INVALID_INPUT", "非法倍率 %r" % (value,))
        _expect(
            ctx.downstream_calls() == calls_before,
            "非法倍率 %r 不得调用下游" % (value,),
        )
        _expect(_total(ctx, "A") == total_before, "非法倍率 %r 不得写入历史" % (value,))

    # 非有限常量（非标准 JSON）同样拒绝且无副作用。
    status, payload = ctx.request(
        "POST", "/api/simulation/run", role="A",
        raw_body='{"caseId":"%s","loadFactor":NaN}' % CASE_ID,
        content_type="application/json",
    )
    _assert_error(status, payload, 400, "INVALID_INPUT", "非有限倍率 NaN")
    _expect(ctx.downstream_calls() == calls_before, "非有限倍率不得调用下游")
    _expect(_total(ctx, "A") == total_before, "非有限倍率不得写入历史")


def _check_entry_other_validation_rejected(ctx):
    calls_before = ctx.downstream_calls()
    total_before = _total(ctx, "A")

    def expect_rejected(status, payload, expected_status, expected_code, label):
        _assert_error(status, payload, expected_status, expected_code, label)
        _expect(ctx.downstream_calls() == calls_before, "%s 不得调用下游" % label)
        _expect(_total(ctx, "A") == total_before, "%s 不得写入历史" % label)

    cases = [
        ({"caseId": ""}, 400, "INVALID_INPUT", "空 caseId"),
        ({"caseId": "   "}, 400, "INVALID_INPUT", "全空白 caseId"),
        ({"caseId": 123}, 400, "INVALID_INPUT", "非字符串 caseId"),
        ({"caseId": " two-bus-20kv-v1 "}, 400, "INVALID_INPUT", "带多余空白 caseId"),
        ({"caseId": "unknown-case"}, 404, "UNKNOWN_CASE", "未知算例"),
        ({"loadFactor": 1.0}, 400, "INVALID_INPUT", "缺少 caseId"),
        ({"caseId": CASE_ID, "loadFactor": 1.0, "userId": "x"}, 400, "INVALID_INPUT", "额外字段 userId"),
        ({"caseId": CASE_ID, "loadFactor": 1.0, "tenantId": "x"}, 400, "INVALID_INPUT", "额外字段 tenantId"),
        ({"caseId": CASE_ID, "loadFactor": 1.0, "runId": "x"}, 400, "INVALID_INPUT", "额外字段 runId"),
        ({"caseId": CASE_ID, "loadFactor": 1.0, "endpoint": "x"}, 400, "INVALID_INPUT", "额外字段 endpoint"),
    ]
    for body, expected_status, expected_code, label in cases:
        status, payload = ctx.request(
            "POST", "/api/simulation/run", role="A", json_body=body
        )
        expect_rejected(status, payload, expected_status, expected_code, label)

    raw_cases = [
        (
            '{"caseId":"%s","caseId":"%s","loadFactor":1.0}' % (CASE_ID, CASE_ID),
            "重复键",
            400,
            "INVALID_INPUT",
        ),
        (
            '{"caseId":"%s","loadFactor":1.0} trailing' % CASE_ID,
            "尾随内容",
            400,
            "INVALID_INPUT",
        ),
        (
            '{"caseId":"%s","loadFactor":1.0}',
            "媒体类型 text/plain",
            415,
            "UNSUPPORTED_MEDIA_TYPE",
        ),
    ]
    for raw, label, expected_status, expected_code in raw_cases:
        content_type = "text/plain" if expected_status == 415 else "application/json"
        status, payload = ctx.request(
            "POST", "/api/simulation/run", role="A",
            raw_body=raw, content_type=content_type,
        )
        expect_rejected(status, payload, expected_status, expected_code, label)

    # 正文长度边界：4097 字节 → 413；恰好 4096 字节 → 受理。
    base = '{"caseId":"%s","loadFactor":1.0}' % CASE_ID
    oversized = base + " " * (MAX_BODY_BYTES + 1 - len(base.encode("utf-8")))
    status, payload = ctx.request(
        "POST", "/api/simulation/run", role="A",
        raw_body=oversized, content_type="application/json",
    )
    expect_rejected(status, payload, 413, "PAYLOAD_TOO_LARGE", "正文 4097 字节")

    exact = base + " " * (MAX_BODY_BYTES - len(base.encode("utf-8")))
    _expect(len(exact.encode("utf-8")) == MAX_BODY_BYTES, "构造的 4096 字节正文长度不符")
    calls_mark = ctx.downstream_calls()
    status, payload = ctx.request(
        "POST", "/api/simulation/run", role="A",
        raw_body=exact, content_type="application/json",
    )
    _expect(status == 200, "恰好 4096 字节的合法正文应被受理，实际 %s" % status)
    _expect(ctx.downstream_calls() == calls_mark + 1, "4096 字节受理应调用下游一次")
    _expect(_total(ctx, "A") == total_before + 1, "4096 字节受理应写入一条历史")


def _check_run_multiplier_1_25_values(ctx):
    status, payload = _post_run(ctx, "A", 1.25)
    _expect(status == 200, "倍率 1.25 应成功，实际 %s" % status)
    _assert_success_values(payload, 1.25)


def _check_run_multiplier_1_0_values(ctx):
    status, explicit = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "显式倍率 1.0 应成功，实际 %s" % status)
    _assert_success_values(explicit, 1.0)

    status, omitted = ctx.request(
        "POST", "/api/simulation/run", role="A", json_body={"caseId": CASE_ID}
    )
    _expect(status == 200, "省略 loadFactor 应成功，实际 %s" % status)
    _assert_success_values(omitted, 1.0)
    _expect(
        omitted["buses"] == explicit["buses"]
        and omitted["lines"] == explicit["lines"],
        "省略 loadFactor 与显式 1.0 的数值结果应等价",
    )


def _check_history_success_semantics(ctx):
    status, run = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)
    status, listing = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "A 列表应返回 200，实际 %s" % status)
    matches = [
        item for item in (listing.get("data") or [])
        if isinstance(item, dict) and item.get("runId") == run["runId"]
    ]
    _expect(len(matches) == 1, "新成功记录应恰出现一次于列表首页")
    item = matches[0]
    _expect(
        set(item) == {"runId", "caseId", "loadFactor", "createdAt", "status"},
        "成功列表摘要键集不符: %r" % (sorted(item),),
    )
    _expect(item["caseId"] == CASE_ID, "列表 caseId 不符")
    _expect(item["loadFactor"] == 1.0, "列表 loadFactor 不符")
    _expect(item["status"] == "SUCCESS", "列表 status 应为 SUCCESS")
    _expect(
        isinstance(item["createdAt"], str)
        and re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?Z$", item["createdAt"]),
        "createdAt 应为 ISO 8601 UTC 字符串: %r" % (item["createdAt"],),
    )
    for field in ("tenantId", "userId", "owner", "ownerId", "tenant", "user"):
        _expect(field not in item, "列表摘要不得含归属字段 %s" % field)

    status, detail = _detail(ctx, "A", run["runId"])
    _expect(status == 200, "成功详情应返回 200，实际 %s" % status)
    _expect(
        set(detail)
        == {"runId", "caseId", "loadFactor", "createdAt", "status", "result"},
        "成功详情键集不符: %r" % (sorted(detail),),
    )
    _expect(detail["runId"] == run["runId"], "详情外层 runId 不符")
    _expect(detail["status"] == "SUCCESS", "成功详情 status 应为 SUCCESS")
    _expect(detail["createdAt"] == item["createdAt"], "详情/列表 createdAt 不一致")
    _expect(
        detail["result"] == run,
        "成功详情 result 应等于当次完整成功响应",
    )
    _expect(
        detail["result"].get("runId") == detail["runId"],
        "详情外层与内层 runId 应一致",
    )
    _expect("errorCode" not in detail, "成功详情应省略 errorCode")
    for field in ("tenantId", "userId", "owner", "ownerId", "tenant", "user"):
        _expect(field not in detail, "详情不得含归属字段 %s" % field)


def _check_history_failure_semantics(ctx):
    ctx.set_downstream("error_422")
    status, payload = _post_run(ctx, "A", 1.0)
    _assert_error(status, payload, 422, "NOT_CONVERGED", "下游 422 失败")
    status, listing = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "失败后列表应返回 200，实际 %s" % status)
    failures = [
        item for item in (listing.get("data") or [])
        if isinstance(item, dict) and item.get("status") == "NOT_CONVERGED"
    ]
    _expect(len(failures) == 1, "应恰有一条 NOT_CONVERGED 失败历史")
    item = failures[0]
    _expect(
        set(item)
        == {"runId", "caseId", "loadFactor", "createdAt", "status", "errorCode"},
        "失败列表摘要键集不符: %r" % (sorted(item),),
    )
    _expect(item["errorCode"] == item["status"] == "NOT_CONVERGED", "失败 errorCode 应等于 status")
    _expect("result" not in item, "失败列表摘要不得含 result")
    for field in ("tenantId", "userId", "owner", "ownerId", "tenant", "user"):
        _expect(field not in item, "失败摘要不得含归属字段 %s" % field)

    status, detail = _detail(ctx, "A", item["runId"])
    _expect(status == 200, "失败详情应返回 200，实际 %s" % status)
    _expect(
        set(detail)
        == {"runId", "caseId", "loadFactor", "createdAt", "status", "errorCode"},
        "失败详情键集不符（不得含 result）: %r" % (sorted(detail),),
    )
    _expect(detail["status"] == "NOT_CONVERGED", "失败详情 status 不符")
    _expect(detail["errorCode"] == "NOT_CONVERGED", "失败详情 errorCode 应等于 status")
    _expect(detail == item, "失败详情应与失败摘要相同")
    _expect("result" not in detail, "失败详情不得含 result")
    for field in ("tenantId", "userId", "owner", "ownerId", "tenant", "user"):
        _expect(field not in detail, "失败详情不得含归属字段 %s" % field)


def _check_history_uuid_detail_rules(ctx):
    status, run = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)
    status, detail = _detail(ctx, "A", run["runId"])
    _expect(status == 200, "A 读取本人详情应返回 200，实际 %s" % status)
    _expect(
        isinstance(detail, dict) and detail.get("runId") == run["runId"],
        "本人详情 runId 不符",
    )

    # 契约 §4：UUID 大小写均可。
    status, upper = _detail(ctx, "A", run["runId"].upper())
    _expect(status == 200, "大写 runId 详情应返回 200，实际 %s" % status)
    _expect(upper == detail, "大写 runId 详情应与规范小写查询内容等价")

    malformed = [
        "not-a-uuid",
        run["runId"][:-1],
        run["runId"] + "0",
        "gggggggg-gggg-gggg-gggg-gggggggggggg",
        "12345678-1234-1234-1234-12345678901",
    ]
    for bad in malformed:
        status, payload = _detail(ctx, "A", bad)
        _assert_error(status, payload, 400, "INVALID_INPUT", "非法 UUID %r" % (bad,))

    missing = "00000000-0000-4000-8000-000000000000"
    status, payload = _detail(ctx, "A", missing)
    _assert_error(status, payload, 404, "HISTORY_NOT_FOUND", "不存在记录")
    _expect(
        payload["error"]["message"] == "历史记录不存在",
        "不存在记录提示应为“历史记录不存在”",
    )


def _check_history_pagination_bounds(ctx):
    if not ctx.synthetic:
        raise CheckBlocked("分页边界需要空账号历史与固定数据集；真实模式不注入固定数据")
    # 空列表：data=[]，计数为 0，hasNext=false（在任何种子之前验证）。
    status, empty = _list(ctx, "B", page=0, page_size=100)
    _expect(status == 200, "空列表应返回 200，实际 %s" % status)
    _expect(empty.get("data") == [], "空列表 data 应为 []")
    _expect(empty.get("totalElements") == 0, "空列表 totalElements 应为 0")
    _expect(empty.get("totalPages") == 0, "空列表 totalPages 应为 0")
    _expect(empty.get("hasNext") is False, "空列表 hasNext 应为 false")

    records = [
        {
            "runId": "00000000-0000-4000-8000-00000000000%d" % i,
            "createdAt": "2026-12-18T08:00:0%d.000Z" % i,
            "status": "SIMULATION_TIMEOUT",
            "loadFactor": 1.0,
        }
        for i in range(1, 6)
    ]
    ctx.seed("A", records)

    cases = [
        (0, 2, 2, 5, 3, True),
        (1, 2, 2, 5, 3, True),
        (2, 2, 1, 5, 3, False),
        (3, 2, 0, 5, 3, False),
        (99, 2, 0, 5, 3, False),
        (0, 1, 1, 5, 5, True),
        (0, 100, 5, 5, 1, False),
        (1, 100, 0, 5, 1, False),
    ]
    for page, page_size, expected_len, expected_total, expected_pages, expected_next in cases:
        status, listing = _list(ctx, "A", page=page, page_size=page_size)
        _expect(
            status == 200,
            "分页 page=%s pageSize=%s 应返回 200，实际 %s" % (page, page_size, status),
        )
        _expect(
            len(listing.get("data") or []) == expected_len,
            "分页 page=%s pageSize=%s data 长度应为 %s，实际 %s"
            % (page, page_size, expected_len, len(listing.get("data") or [])),
        )
        _expect(
            listing.get("totalElements") == expected_total,
            "分页 page=%s pageSize=%s totalElements 应为 %s，实际 %s"
            % (page, page_size, expected_total, listing.get("totalElements")),
        )
        _expect(
            listing.get("totalPages") == expected_pages,
            "分页 page=%s pageSize=%s totalPages 应为 %s，实际 %s"
            % (page, page_size, expected_pages, listing.get("totalPages")),
        )
        _expect(
            listing.get("hasNext") is expected_next,
            "分页 page=%s pageSize=%s hasNext 应为 %s，实际 %s"
            % (page, page_size, expected_next, listing.get("hasNext")),
        )

    # 默认 page=0、pageSize=20。
    status, defaulted = ctx.request("GET", "/api/simulation/history", role="A")
    _expect(status == 200, "默认分页应返回 200，实际 %s" % status)
    _expect(len(defaulted.get("data") or []) == 5, "默认分页应返回全部 5 条")
    _expect(defaulted.get("totalElements") == 5, "默认分页 totalElements 应为 5")
    _expect(defaulted.get("totalPages") == 1, "默认分页 totalPages 应为 1")
    _expect(defaulted.get("hasNext") is False, "默认分页 hasNext 应为 false")


def _check_history_pagination_invalid(ctx):
    queries = [
        "page=-1",
        "pageSize=0",
        "pageSize=101",
        "page=-5&pageSize=2",
        "page=abc",
        "pageSize=abc",
        "page=1.5",
        "pageSize=1.5",
        "page=1&pageSize=0",
        "page=0&pageSize=101",
    ]
    for query in queries:
        status, payload = ctx.request(
            "GET", "/api/simulation/history?" + query, role="A"
        )
        _assert_error(status, payload, 400, "INVALID_INPUT", "非法分页 %s" % query)


def _check_history_same_millisecond_order(ctx):
    same_millisecond = "2026-12-18T08:00:00.000Z"
    records = [
        {
            "runId": "00000000-0000-4000-8000-00000000000%d" % i,
            "createdAt": same_millisecond,
            "status": "SIMULATION_TIMEOUT",
            "loadFactor": 1.0,
        }
        for i in range(1, 7)
    ]
    records.append(
        {
            "runId": "ffffffff-ffff-4fff-8fff-ffffffffffff",
            "createdAt": "2026-12-18T07:59:59.999Z",
            "status": "SIMULATION_TIMEOUT",
            "loadFactor": 1.0,
        }
    )
    ctx.seed("A", records)

    expected_pages = [
        [
            "00000000-0000-4000-8000-000000000006",
            "00000000-0000-4000-8000-000000000005",
            "00000000-0000-4000-8000-000000000004",
        ],
        [
            "00000000-0000-4000-8000-000000000003",
            "00000000-0000-4000-8000-000000000002",
            "00000000-0000-4000-8000-000000000001",
        ],
        ["ffffffff-ffff-4fff-8fff-ffffffffffff"],
    ]
    for page, expected_ids in enumerate(expected_pages):
        status, listing = _list(ctx, "A", page=page, page_size=3)
        _expect(status == 200, "同毫秒分页 page=%d 应返回 200，实际 %s" % (page, status))
        actual_ids = [
            item.get("runId") for item in (listing.get("data") or [])
            if isinstance(item, dict)
        ]
        _expect(
            actual_ids == expected_ids,
            "同毫秒排序/分页 page=%d 不符：期望 %r，实际 %r"
            % (page, expected_ids, actual_ids),
        )
        _expect(listing.get("totalElements") == 7, "totalElements 应为 7")
        _expect(listing.get("totalPages") == 3, "totalPages 应为 3")
        _expect(listing.get("hasNext") is (page < 2), "hasNext 与页号不一致")


def _check_isolation_same_tenant_read(ctx):
    status, run = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)

    status, existing = _detail(ctx, "B", run["runId"])
    _assert_error(status, existing, 404, "HISTORY_NOT_FOUND", "同租户 B 读 A 记录")
    _expect(
        existing["error"]["message"] == "历史记录不存在",
        "B 读 A 记录提示应为“历史记录不存在”",
    )

    missing = "00000000-0000-4000-8000-000000000000"
    status, absent = _detail(ctx, "B", missing)
    _assert_error(status, absent, 404, "HISTORY_NOT_FOUND", "B 读不存在记录")
    _expect(
        _not_found_signature(status, absent)
        == _not_found_signature(404, existing),
        "同租户他人记录与不存在记录的 404 响应应等价",
    )


def _check_isolation_same_tenant_list(ctx):
    status, a1 = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 第 1 条应成功，实际 %s" % status)
    status, a2 = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 第 2 条应成功，实际 %s" % status)
    status, b1 = _post_run(ctx, "B", 1.0)
    _expect(status == 200, "B 第 1 条应成功，实际 %s" % status)

    status, listing_a = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "A 列表应返回 200，实际 %s" % status)
    ids_a = {
        item.get("runId") for item in (listing_a.get("data") or [])
        if isinstance(item, dict)
    }
    _expect(a1["runId"] in ids_a and a2["runId"] in ids_a, "A 列表应包含本人两条记录")
    _expect(b1["runId"] not in ids_a, "A 列表不得出现同租户 B 的记录")
    if ctx.synthetic:
        _expect(listing_a.get("totalElements") == 2, "A 列表总数应为 2")

    status, listing_b = _list(ctx, "B", page=0, page_size=100)
    _expect(status == 200, "B 列表应返回 200，实际 %s" % status)
    ids_b = {
        item.get("runId") for item in (listing_b.get("data") or [])
        if isinstance(item, dict)
    }
    _expect(b1["runId"] in ids_b, "B 列表应包含本人记录")
    _expect(
        a1["runId"] not in ids_b and a2["runId"] not in ids_b,
        "B 列表不得出现同租户 A 的记录",
    )
    if ctx.synthetic:
        _expect(listing_b.get("totalElements") == 1, "B 列表总数应为 1")


def _check_isolation_cross_tenant_read_equivalence(ctx):
    status, run = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)

    status, existing = _detail(ctx, "C", run["runId"])
    _assert_error(status, existing, 404, "HISTORY_NOT_FOUND", "异租户 C 读 A 记录")
    _expect(
        existing["error"]["message"] == "历史记录不存在",
        "C 读 A 记录提示应为“历史记录不存在”",
    )

    missing = "00000000-0000-4000-8000-000000000000"
    status, absent = _detail(ctx, "C", missing)
    _assert_error(status, absent, 404, "HISTORY_NOT_FOUND", "C 读不存在记录")
    _expect(
        _not_found_signature(status, absent)
        == _not_found_signature(404, existing),
        "异租户他人记录与不存在记录的 404 响应应等价",
    )


def _check_isolation_cross_tenant_counts(ctx):
    status, a1 = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 第 1 条应成功，实际 %s" % status)
    status, a2 = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 第 2 条应成功，实际 %s" % status)
    status, c1 = _post_run(ctx, "C", 1.0)
    _expect(status == 200, "C 第 1 条应成功，实际 %s" % status)

    status, listing_c = _list(ctx, "C", page=0, page_size=100)
    _expect(status == 200, "C 列表应返回 200，实际 %s" % status)
    ids_c = {
        item.get("runId") for item in (listing_c.get("data") or [])
        if isinstance(item, dict)
    }
    _expect(c1["runId"] in ids_c, "C 列表应包含本人记录")
    _expect(
        a1["runId"] not in ids_c and a2["runId"] not in ids_c,
        "C 列表不得出现其他租户 A 的记录",
    )
    if ctx.synthetic:
        _expect(listing_c.get("totalElements") == 1, "C 列表总数应为 1（仅本人）")

    status, listing_a = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "A 列表应返回 200，实际 %s" % status)
    ids_a = {
        item.get("runId") for item in (listing_a.get("data") or [])
        if isinstance(item, dict)
    }
    _expect(a1["runId"] in ids_a and a2["runId"] in ids_a, "A 列表应包含本人两条记录")
    _expect(c1["runId"] not in ids_a, "A 列表不得出现异租户 C 的记录")
    if ctx.synthetic:
        _expect(listing_a.get("totalElements") == 2, "A 列表总数应为 2")


def _check_isolation_account_switch(ctx):
    status, a1 = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)

    # 换到异租户 C：只应看到 C 自己的数据。
    status, listing_c = _list(ctx, "C", page=0, page_size=100)
    _expect(status == 200, "C 列表应返回 200，实际 %s" % status)
    ids_c = {
        item.get("runId") for item in (listing_c.get("data") or [])
        if isinstance(item, dict)
    }
    _expect(a1["runId"] not in ids_c, "换号后 C 列表不得残留 A 的记录")
    if ctx.synthetic:
        _expect(listing_c.get("totalElements") == 0, "换号后 C 初始总数应为 0")

    status, c1 = _post_run(ctx, "C", 1.0)
    _expect(status == 200, "C 创建成功记录应返回 200，实际 %s" % status)
    status, listing_c2 = _list(ctx, "C", page=0, page_size=100)
    _expect(status == 200, "C 再次列表应返回 200，实际 %s" % status)
    ids_c2 = {
        item.get("runId") for item in (listing_c2.get("data") or [])
        if isinstance(item, dict)
    }
    _expect(c1["runId"] in ids_c2, "换号后 C 应看到自己新建的记录")
    _expect(a1["runId"] not in ids_c2, "换号后 C 列表不得出现 A 的记录")
    if ctx.synthetic:
        _expect(listing_c2.get("totalElements") == 1, "换号后 C 总数应为 1")

    # 再换回 A：只应看到 A 自己的数据，不残留 C 的记录。
    status, listing_a = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "A 列表应返回 200，实际 %s" % status)
    ids_a = {
        item.get("runId") for item in (listing_a.get("data") or [])
        if isinstance(item, dict)
    }
    _expect(a1["runId"] in ids_a, "换回 A 应看到本人记录")
    _expect(c1["runId"] not in ids_a, "换回 A 列表不得残留 C 的记录")
    if ctx.synthetic:
        _expect(listing_a.get("totalElements") == 1, "换回 A 总数应为 1")


def _check_fault_slow_body_timeout(ctx):
    calls_before = ctx.downstream_calls()
    ctx.set_downstream("slow_body")
    status, payload = _post_run(ctx, "A", 1.0)
    _assert_error(status, payload, 504, "SIMULATION_TIMEOUT", "慢正文超时")
    _expect(
        ctx.downstream_calls() == calls_before + 1,
        "慢正文超时只应调用下游一次（不自动重试），实际增加 %s"
        % (ctx.downstream_calls() - calls_before),
    )
    status, listing = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "超时后列表应返回 200，实际 %s" % status)
    _expect(listing.get("totalElements") == 1, "超时后应恰有一条失败历史")
    data = listing.get("data") or []
    _expect(len(data) == 1, "超时后列表 data 应恰有 1 项")
    record = data[0]
    _expect(record.get("status") == "SIMULATION_TIMEOUT", "超时历史 status 应为 SIMULATION_TIMEOUT")
    _expect(
        record.get("errorCode") == record.get("status"),
        "超时历史 errorCode 应等于 status",
    )


def _check_fault_connection_refused(ctx):
    status, old = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)
    ctx.stop_downstream()
    status, payload = _post_run(ctx, "A", 1.0)
    _assert_error(status, payload, 503, "SIMULATION_UNAVAILABLE", "下游连接被拒")
    status, listing = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "停服时列表仍应可读（200），实际 %s" % status)
    _expect(listing.get("totalElements") == 2, "停服受理应新增一条失败历史")
    data = listing.get("data") or []
    failures = [
        item for item in data
        if isinstance(item, dict) and item.get("status") != "SUCCESS"
    ]
    _expect(len(failures) == 1, "应恰有一条失败历史")
    failure = failures[0]
    _expect(
        failure.get("status") == "SIMULATION_UNAVAILABLE",
        "连接被拒历史 status 应为 SIMULATION_UNAVAILABLE",
    )
    _expect(
        failure.get("errorCode") == failure.get("status"),
        "连接被拒历史 errorCode 应等于 status",
    )
    # 停服时旧成功记录仍可读。
    status, detail = _detail(ctx, "A", old["runId"])
    _expect(status == 200, "停服时旧成功详情仍应可读（200），实际 %s" % status)
    _expect(
        isinstance(detail, dict) and detail.get("runId") == old["runId"],
        "停服时旧详情 runId 不符",
    )


def _check_fault_downstream_mapping(ctx):
    scenarios = [
        ("error_422", 422, "NOT_CONVERGED"),
        ("error_502", 502, "SIMULATION_BAD_RESPONSE"),
        ("error_500", 502, "SIMULATION_BAD_RESPONSE"),
        ("error_503", 503, "SIMULATION_UNAVAILABLE"),
        ("error_504", 502, "SIMULATION_BAD_RESPONSE"),  # 时限内收到 504 → 不匹配错误码
        ("invalid_body", 502, "SIMULATION_BAD_RESPONSE"),
    ]
    known_ids = set()
    for mode, expected_status, expected_code in scenarios:
        ctx.set_downstream(mode)
        status, payload = _post_run(ctx, "A", 1.0)
        _assert_error(
            status, payload, expected_status, expected_code,
            "下游模式 %s" % mode,
        )
        status, listing = _list(ctx, "A", page=0, page_size=100)
        _expect(status == 200, "%s 失败后列表应返回 200，实际 %s" % (mode, status))
        data = listing.get("data") or []
        records = {
            item.get("runId"): item for item in data if isinstance(item, dict)
        }
        new_ids = set(records) - known_ids
        _expect(
            len(new_ids) == 1,
            "下游模式 %s 受理失败后应恰新增一条历史，实际新增 %d"
            % (mode, len(new_ids)),
        )
        record = records[next(iter(new_ids))]
        _expect(
            record.get("status") == expected_code,
            "下游模式 %s 历史 status 应为 %s，实际 %r"
            % (mode, expected_code, record.get("status")),
        )
        _expect(
            record.get("errorCode") == record.get("status"),
            "下游模式 %s 历史 errorCode 应等于 status" % mode,
        )
        known_ids = set(records)
    _expect(len(known_ids) == len(scenarios), "每个失败场景应各落库一条历史")


def _check_fault_recovery_retry(ctx):
    status, old = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)
    ctx.stop_downstream()
    status, payload = _post_run(ctx, "A", 1.0)
    _assert_error(status, payload, 503, "SIMULATION_UNAVAILABLE", "停服受理")
    status, listing = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "停服时列表应可读，实际 %s" % status)
    _expect(listing.get("totalElements") == 2, "停服受理后应有 2 条历史")
    records = {
        item.get("runId"): item for item in (listing.get("data") or [])
        if isinstance(item, dict)
    }
    failures = [rid for rid, item in records.items() if item.get("status") != "SUCCESS"]
    _expect(len(failures) == 1, "停服后应恰有一条失败历史")
    failure_id = failures[0]

    ctx.start_downstream()
    status, retried = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "恢复后重试应成功，实际 %s" % status)
    _expect(
        isinstance(retried, dict) and isinstance(retried.get("runId"), str),
        "重试响应缺少 runId",
    )
    _expect(
        retried["runId"] not in (old["runId"], failure_id),
        "恢复后重试应生成新的 runId",
    )
    status, listing = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "恢复后列表应返回 200，实际 %s" % status)
    _expect(listing.get("totalElements") == 3, "恢复后重试应新增成功记录（共 3 条）")
    records = {
        item.get("runId"): item for item in (listing.get("data") or [])
        if isinstance(item, dict)
    }
    _expect(
        set(records) == {old["runId"], failure_id, retried["runId"]},
        "旧成功、旧失败与新成功记录都应保留",
    )
    _expect(records[old["runId"]].get("status") == "SUCCESS", "旧成功记录应保留")
    _expect(
        records[failure_id].get("status") == "SIMULATION_UNAVAILABLE",
        "旧失败记录应保留",
    )
    _expect(
        records[retried["runId"]].get("status") == "SUCCESS",
        "新成功记录应已落库",
    )


def _check_restart_persistence(ctx):
    status, saved = _post_run(ctx, "A", 1.0)
    _expect(status == 200, "A 创建成功记录应返回 200，实际 %s" % status)
    ctx.set_downstream("error_422")
    status, payload = _post_run(ctx, "A", 1.0)
    _assert_error(status, payload, 422, "NOT_CONVERGED", "重启前的失败记录")

    status, before = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "重启前列表应返回 200，实际 %s" % status)
    _expect(before.get("totalElements") == 2, "重启前应有 2 条历史")
    ids_before = {
        item.get("runId") for item in (before.get("data") or [])
        if isinstance(item, dict)
    }

    ctx.restart()

    status, after = _list(ctx, "A", page=0, page_size=100)
    _expect(status == 200, "重启后列表应返回 200，实际 %s" % status)
    _expect(after.get("totalElements") == 2, "重启后历史不应丢失（应仍为 2 条）")
    ids_after = {
        item.get("runId") for item in (after.get("data") or [])
        if isinstance(item, dict)
    }
    _expect(ids_after == ids_before, "重启后历史 runId 集合应保持不变")

    records = {
        item.get("runId"): item for item in (after.get("data") or [])
        if isinstance(item, dict)
    }
    failure_ids = [
        rid for rid, item in records.items() if item.get("status") != "SUCCESS"
    ]
    _expect(len(failure_ids) == 1, "重启后应保留一条失败历史")
    _expect(
        records[failure_ids[0]].get("status") == "NOT_CONVERGED",
        "重启后失败历史状态应保持 NOT_CONVERGED",
    )

    status, detail = _detail(ctx, "A", saved["runId"])
    _expect(status == 200, "重启后成功详情应仍可读（200），实际 %s" % status)
    _expect(
        isinstance(detail, dict) and detail.get("status") == "SUCCESS",
        "重启后成功详情 status 应为 SUCCESS",
    )
    _expect("result" in detail, "重启后成功详情应仍含完整 result")
    _expect(
        isinstance(detail.get("result"), dict)
        and detail["result"].get("runId") == saved["runId"],
        "重启后详情 result.runId 应与外层一致",
    )


_CHECKS = (
    ("auth_anonymous_401", _check_auth_anonymous_401),
    ("auth_system_admin_403", _check_auth_system_admin_403),
    ("auth_tenant_admin_403", _check_auth_tenant_admin_403),
    ("auth_regular_user_403", _check_auth_regular_user_403),
    ("auth_engineer_allowed", _check_auth_engineer_allowed),
    ("entry_invalid_multiplier_rejected", _check_entry_invalid_multiplier_rejected),
    ("entry_other_validation_rejected", _check_entry_other_validation_rejected),
    ("run_multiplier_1_25_values", _check_run_multiplier_1_25_values),
    ("run_multiplier_1_0_values", _check_run_multiplier_1_0_values),
    ("history_success_semantics", _check_history_success_semantics),
    ("history_failure_semantics", _check_history_failure_semantics),
    ("history_uuid_detail_rules", _check_history_uuid_detail_rules),
    ("history_pagination_bounds", _check_history_pagination_bounds),
    ("history_pagination_invalid", _check_history_pagination_invalid),
    ("history_same_millisecond_order", _check_history_same_millisecond_order),
    ("isolation_same_tenant_read", _check_isolation_same_tenant_read),
    ("isolation_same_tenant_list", _check_isolation_same_tenant_list),
    ("isolation_cross_tenant_read_equivalence", _check_isolation_cross_tenant_read_equivalence),
    ("isolation_cross_tenant_counts", _check_isolation_cross_tenant_counts),
    ("isolation_account_switch", _check_isolation_account_switch),
    ("fault_slow_body_timeout", _check_fault_slow_body_timeout),
    ("fault_connection_refused", _check_fault_connection_refused),
    ("fault_downstream_mapping", _check_fault_downstream_mapping),
    ("fault_recovery_retry", _check_fault_recovery_retry),
    ("restart_persistence", _check_restart_persistence),
)
assert tuple(name for name, _ in _CHECKS) == CHECK_IDS


# ---------------------------------------------------------------------------
# 合成自检
# ---------------------------------------------------------------------------


def _run_synthetic_suite(mutation):
    results = []
    for check_id, func in _CHECKS:
        env = SyntheticEnvironment(mutation=mutation)
        status = "通过"
        detail = "ok"
        try:
            env.start()
            func(_SyntheticContext(env))
        except CheckFailure as exc:
            status, detail = "失败", str(exc)
        except CheckBlocked as exc:
            status, detail = "阻塞", str(exc)
        except Exception as exc:  # noqa: BLE001 - 意外异常也按失败记录
            status, detail = "失败", "未预期异常: %s: %s" % (type(exc).__name__, exc)
        finally:
            env.close()
        results.append({"id": check_id, "status": status, "detail": detail})
    return results


def _reference_report(checks):
    failed_ids = [item["id"] for item in checks if item["status"] == "失败"]
    passed = all(item["status"] == "通过" for item in checks)
    return {
        "label": "synthetic_selfcheck",
        "counts_as_real": False,
        "passed": passed,
        "total": len(checks),
        "passed_count": sum(1 for item in checks if item["status"] == "通过"),
        "failed_ids": failed_ids,
        "checks": checks,
    }


def run_selfcheck():
    """运行合成参考桩与全部命名变异自检；结果标注 synthetic_selfcheck。"""
    reference_checks = _run_synthetic_suite(None)
    reference = _reference_report(reference_checks)

    mutants = []
    for name in MUTATION_NAMES:
        checks = _run_synthetic_suite(name)
        hit_ids = [item["id"] for item in checks if item["status"] == "失败"]
        expected = list(MUTATION_EXPECTATIONS[name])
        missed = [cid for cid in expected if cid not in hit_ids]
        unexpected = [cid for cid in hit_ids if cid not in expected]
        mutants.append(
            {
                "name": name,
                "label": "synthetic_selfcheck",
                "counts_as_real": False,
                "description": MUTATION_DESCRIPTIONS.get(name, name),
                "killed": bool(hit_ids),
                "hit_ids": hit_ids,
                "expected_hit_ids": expected,
                "missed_expected_ids": missed,
                "unexpected_hit_ids": unexpected,
            }
        )

    all_passed = bool(
        reference["passed"]
        and all(
            mutant["killed"]
            and not mutant["missed_expected_ids"]
            and not mutant["unexpected_hit_ids"]
            for mutant in mutants
        )
    )
    return {
        "schema": 1,
        "mode": "synthetic_selfcheck",
        "label": "synthetic_selfcheck",
        "counts_as_real": False,
        "reference": reference,
        "mutants": mutants,
        "mutants_total": len(mutants),
        "mutants_killed": sum(1 for mutant in mutants if mutant["killed"]),
        "all_passed": all_passed,
    }


# ---------------------------------------------------------------------------
# 真实模式
# ---------------------------------------------------------------------------

_REAL_TOKEN_ENV = (
    ("A", "INT_TOKEN_A"),
    ("B", "INT_TOKEN_B"),
    ("C", "INT_TOKEN_C"),
    ("system_admin", "INT_TOKEN_SYSTEM_ADMIN"),
    ("tenant_admin", "INT_TOKEN_TENANT_ADMIN"),
    ("user", "INT_TOKEN_USER"),
)


def _real_report(base_url, checks, blocked_reason):
    summary = {"total": len(checks), "通过": 0, "失败": 0, "阻塞": 0}
    for check in checks:
        summary[check["status"]] = summary.get(check["status"], 0) + 1
    if not blocked_reason and summary["阻塞"]:
        blocked_reason = "存在阻塞项：需隔离实例、故障注入或合成观测，阻塞项不计通过"
    return {
        "schema": 1,
        "mode": "real",
        "label": "real",
        "counts_as_real": True,
        "synthetic_selfcheck_counted": False,
        "target": {"baseUrl": base_url or None},
        "blocked_reason": blocked_reason,
        "checks": checks,
        "summary": summary,
    }


def _blocked_all_real_report(base_url, reason):
    checks = [
        {"id": check_id, "status": "阻塞", "detail": reason}
        for check_id in CHECK_IDS
    ]
    return _real_report(base_url, checks, reason)


def run_real_checks():
    """对真实目标执行可自动化的 HTTP 检查；返回 (report, ok)。

    缺配置、目标不可达或 A 令牌无效时全部 25 项输出“阻塞”。真实模式不运行
    合成桩/变异自检，合成结果不计入真实通过数。
    """
    base_url = os.environ.get("INT_BASE_URL", "").strip()
    missing = []
    if not base_url:
        missing.append("INT_BASE_URL")
    tokens = {}
    for role, env_name in _REAL_TOKEN_ENV:
        value = os.environ.get(env_name, "").strip()
        if not value:
            missing.append(env_name)
        else:
            tokens[role] = value
    if missing:
        reason = "缺少必填配置: " + ", ".join(missing)
        return _blocked_all_real_report(base_url, reason), False

    # 预检：目标可达 + A 令牌有效；任一不满足则全部阻塞（不把连接失败当通过）。
    try:
        status, _ = _raw_http_call(
            base_url,
            "GET",
            "/api/simulation/history?page=0&pageSize=1",
            token=tokens["A"],
            timeout=3.0,
        )
    except (OSError, http.client.HTTPException, ValueError) as exc:
        reason = "目标不可达或无法连接: %s: %s" % (type(exc).__name__, exc)
        return _blocked_all_real_report(base_url, reason), False
    if status in (401, 403):
        reason = "账号令牌无效或无权限（INT_TOKEN_A 探测返回 %d）" % status
        return _blocked_all_real_report(base_url, reason), False

    ctx = _RealContext(base_url, tokens)
    checks = []
    for check_id, func in _CHECKS:
        status_text = "通过"
        detail = "ok"
        try:
            func(ctx)
        except CheckBlocked as exc:
            status_text, detail = "阻塞", str(exc)
        except CheckFailure as exc:
            status_text, detail = "失败", str(exc)
        except Exception as exc:  # noqa: BLE001 - 意外异常也按失败记录
            status_text, detail = "失败", "未预期异常: %s: %s" % (type(exc).__name__, exc)
        checks.append({"id": check_id, "status": status_text, "detail": detail})
    report = _real_report(base_url, checks, "")
    ok = all(item["status"] == "通过" for item in checks)
    return report, ok


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="int_harness.py",
        description="INT 仿真接口测试工装（仅标准库；合成自检 + 真实模式）",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--selfcheck", action="store_true",
        help="运行合成参考桩与变异自检（synthetic_selfcheck，不计入真实通过数）",
    )
    group.add_argument(
        "--real", action="store_true",
        help="对真实目标发 HTTP（需 INT_BASE_URL 与 INT_TOKEN_*；令牌获取不在范围）",
    )
    parser.add_argument(
        "--result-file", default=None,
        help="结构化结果 JSON 输出路径（--real 缺省写 ./int_harness_real_result.json）",
    )
    args = parser.parse_args(argv)

    if args.selfcheck:
        result = run_selfcheck()
        ok = bool(result["all_passed"])
        default_result = None
    else:
        result, ok = run_real_checks()
        default_result = "int_harness_real_result.json"

    result_path = args.result_file or default_result
    if result_path:
        path = Path(result_path)
        if path.parent and str(path.parent) not in ("", "."):
            path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
