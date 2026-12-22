"""执行入口有效性四结论判据（requirements 第 2 节）。

`classify_run` 是纯函数：只解析传入的退出码、unittest 摘要文本与关键断言结果，
不访问文件、网络、子进程或环境变量。

判定顺序（命中即止，见 requirements 第 2 节）：
1. 无效：全跳过、零发现、零执行、关键断言总数 0、执行器异常、摘要缺失/不完整；
2. 证据不足：blocked（环境/版本/账号/设备不具备）；或有关键断言跳过/缺项且无失败；
3. 失败：关键断言失败、失败数 > 0、错误数 > 0 或非零退出（有执行且无阻塞）；
4. 通过：正数发现执行、无跳过、必选关键断言全部 PASS、失败/错误为 0、退出码 0、
   摘要完整、无阻塞。
"""
import re

_PASS = "通过"
_FAIL = "失败"
_INVALID = "无效"
_INSUFFICIENT = "证据不足"

_RAN_RE = re.compile(r"^Ran (\d+) tests? in \S+\s*$", re.MULTILINE)
_RESULT_RE = re.compile(r"^(OK|FAILED)(?: \((.*)\))?\s*$", re.MULTILINE)
_COUNT_RE = re.compile(r"([A-Za-z ]+?)=(\d+)")

_KEY_STATUSES = {
    "PASS": "PASS",
    "PASSED": "PASS",
    "通过": "PASS",
    "FAIL": "FAIL",
    "FAILED": "FAIL",
    "失败": "FAIL",
    "SKIP": "SKIP",
    "SKIPPED": "SKIP",
    "跳过": "SKIP",
}


def _as_text(value):
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return str(value)


def _key_status(value):
    if value is None:
        return None
    return _KEY_STATUSES.get(str(value).strip().upper())


def _parse_summary(stdout, stderr):
    """解析 unittest 摘要；返回 (counts, problem)。摘要缺失/不完整时 counts 为 None。"""
    text = _as_text(stdout) + "\n" + _as_text(stderr)
    ran = list(_RAN_RE.finditer(text))
    results = list(_RESULT_RE.finditer(text))
    if not ran or not results:
        return None, "摘要缺失（未找到 Ran N tests 或 OK/FAILED 终态行）"
    if len(ran) != 1 or len(results) != 1:
        return None, "摘要不完整（Ran 或终态行出现多次）"
    if ran[0].start() > results[0].start():
        return None, "摘要不完整（Ran 行未出现在终态行之前）"
    if text[results[0].end():].strip():
        return None, "摘要不完整（终态行之后仍有内容）"
    status_word = results[0].group(1)
    counts = {"skipped": 0, "failures": 0, "errors": 0}
    for name, number in _COUNT_RE.findall(results[0].group(2) or ""):
        name = name.strip().lower()
        if name in counts:
            counts[name] = int(number)
    discovered = int(ran[0].group(1))
    skipped = counts["skipped"]
    if skipped > discovered:
        return None, f"摘要不完整（skipped={skipped} 超过 Ran {discovered}）"
    counts.update(
        discovered=discovered,
        executed=discovered - skipped,
        status_word=status_word,
    )
    return counts, None


def _result(status, reasons):
    return {"status": status, "reasons": list(reasons)}


def classify_run(exit_code, stdout="", stderr="", *, required_keys=(),
                 key_results=None, blocked=False, error=None):
    """按四结论判据分类一次执行，返回 {"status": ..., "reasons": [...]}。"""
    counts, summary_problem = _parse_summary(stdout, stderr)

    required = tuple(required_keys or ())
    raw_results = {} if key_results is None else dict(key_results)
    key_total = len(required) if required and raw_results else 0
    statuses = {key: _key_status(raw_results.get(key)) for key in required}
    absent = [key for key in required if key not in raw_results]
    unknown = [key for key in required if key in raw_results and statuses[key] is None]
    key_failed = [key for key in required if statuses[key] == "FAIL"]
    key_skipped = [key for key in required if statuses[key] == "SKIP"]

    # 1. 无效（优先于 blocked/失败；退出码非零但零执行仍优先判无效）。
    invalid = []
    if error:
        invalid.append(f"执行器异常：{_as_text(error).strip() or '未提供详情'}")
    if exit_code is None:
        invalid.append("退出码缺失（执行器未给出退出码）")
    if summary_problem:
        invalid.append(summary_problem)
    if counts is not None:
        if counts["discovered"] == 0:
            invalid.append("零发现（Ran 0 tests）")
        elif counts["skipped"] >= counts["discovered"]:
            invalid.append(f"全跳过（skipped={counts['skipped']}/{counts['discovered']}）")
        if counts["executed"] <= 0:
            invalid.append(f"零执行（executed={counts['executed']}）")
    if key_total == 0:
        invalid.append("关键断言总数为 0（required_keys 或 key_results 为空）")
    if invalid:
        return _result(_INVALID, invalid)

    discovered = counts["discovered"]
    executed = counts["executed"]
    skipped = counts["skipped"]
    failures = counts["failures"]
    errors = counts["errors"]

    failure_signs = []
    if key_failed:
        failure_signs.append("关键断言失败：" + "、".join(key_failed))
    if failures > 0:
        failure_signs.append(f"失败数={failures}")
    if errors > 0:
        failure_signs.append(f"错误数={errors}")
    if exit_code != 0:
        failure_signs.append(f"非零退出码={exit_code}")

    # 2. 证据不足：阻塞优先于失败，但保留失败迹象。
    if blocked:
        reasons = ["blocked=True（环境/版本/账号/设备不具备）"]
        if failure_signs:
            reasons.append("存在失败迹象（因阻塞不判失败）：" + "；".join(failure_signs))
        return _result(_INSUFFICIENT, reasons)

    # 3. 失败（有执行且无阻塞；与跳过并存时仍判失败）。
    if failure_signs:
        if skipped > 0 or key_skipped:
            failure_signs.append("同时存在跳过（按失败判，不降级为证据不足）")
        return _result(_FAIL, failure_signs)

    # 4. 证据不足：关键断言跳过/缺项，或存在任何跳过（不满足"无跳过"）。
    insufficient = []
    if skipped > 0:
        insufficient.append(f"存在跳过（skipped={skipped}/{discovered}）")
    if key_skipped:
        insufficient.append("关键断言跳过：" + "、".join(key_skipped))
    if absent:
        insufficient.append("关键断言结果缺项：" + "、".join(absent))
    if unknown:
        insufficient.append("关键断言结果无法识别：" + "、".join(unknown))
    if insufficient:
        return _result(_INSUFFICIENT, insufficient)

    # 5. 通过：此时已满足正数发现/执行、无跳过、必选关键断言全部 PASS、
    #    失败/错误为 0、退出码 0、摘要完整、无阻塞。
    return _result(_PASS, [
        f"发现 {discovered}、执行 {executed}、无跳过；"
        f"{key_total} 项关键断言全部 PASS；失败/错误为 0；"
        f"退出码 0；摘要完整；无阻塞"
    ])
