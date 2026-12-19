"""Temporary Sprint 3 integration harness using real pandapower.

This is the backend author's contract harness, not the official同学1 deliverable. It supports the merged
two-bus factor contract and the Sprint 3 three-bus draft so core can be exercised over real HTTP while the
official S1 implementation is pending.
"""
import math
from flask import Flask, request

import pandapower as pp


CASE_TWO = "two-bus-20kv-v1"
CASE_THREE = "three-bus-20kv-v1"
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 4096


def error(code, message, status):
    return {"error": {"code": code, "message": message}}, status


def finite(value):
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("non-finite result")
    return result


def two_bus(load_factor=1.0):
    if type(load_factor) not in (int, float) or not 0.5 <= load_factor <= 1.5:
        raise ValueError("invalid factor")
    net = pp.create_empty_network(name=CASE_TWO, f_hz=50, sn_mva=1)
    slack = pp.create_bus(net, vn_kv=20, name="BUS-SLACK")
    load = pp.create_bus(net, vn_kv=20, name="BUS-LOAD")
    pp.create_ext_grid(net, slack, vm_pu=1.0, va_degree=0)
    pp.create_line_from_parameters(net, slack, load, name="LINE-1", length_km=1, r_ohm_per_km=0.2,
                                   x_ohm_per_km=0.4, c_nf_per_km=0, g_us_per_km=0, max_i_ka=0.1)
    pp.create_load(net, load, name="LOAD", p_mw=1.0, q_mvar=0.3, scaling=load_factor)
    pp.runpp(net, algorithm="nr", init="flat", tolerance_mva=1e-10, numba=False)
    return result(net)


def three_bus(loads):
    if not isinstance(loads, list) or len(loads) != 2:
        raise ValueError("invalid loads")
    by_bus = {}
    for item in loads:
        if not isinstance(item, dict) or set(item) != {"busId", "pMw", "qMvar"}:
            raise ValueError("invalid load shape")
        bus = item["busId"]
        p, q = item["pMw"], item["qMvar"]
        if bus not in ("BUS-A", "BUS-B") or bus in by_bus:
            raise ValueError("invalid bus")
        if type(p) not in (int, float) or type(q) not in (int, float):
            raise ValueError("invalid load type")
        if not (math.isfinite(p) and math.isfinite(q) and 0 <= p <= 2 and 0 <= q <= 0.6):
            raise ValueError("invalid load range")
        by_bus[bus] = (p, q)
    if set(by_bus) != {"BUS-A", "BUS-B"}:
        raise ValueError("missing load")
    net = pp.create_empty_network(name=CASE_THREE, f_hz=50, sn_mva=1)
    slack = pp.create_bus(net, vn_kv=20, name="BUS-SLACK")
    bus_a = pp.create_bus(net, vn_kv=20, name="BUS-A")
    bus_b = pp.create_bus(net, vn_kv=20, name="BUS-B")
    pp.create_ext_grid(net, slack, vm_pu=1.0, va_degree=0)
    for name, source, target in (("LINE-1", slack, bus_a), ("LINE-2", bus_a, bus_b)):
        pp.create_line_from_parameters(net, source, target, name=name, length_km=1, r_ohm_per_km=0.2,
                                       x_ohm_per_km=0.4, c_nf_per_km=0, g_us_per_km=0, max_i_ka=0.1)
    for bus, element in (("BUS-A", bus_a), ("BUS-B", bus_b)):
        p, q = by_bus[bus]
        pp.create_load(net, element, name="LOAD-" + bus, p_mw=p, q_mvar=q)
    pp.runpp(net, algorithm="nr", init="flat", tolerance_mva=1e-10, numba=False)
    return result(net)


def result(net):
    if not net.converged:
        raise RuntimeError("did not converge")
    return {
        "caseId": net.name,
        "converged": True,
        "buses": [{"id": name, "voltagePu": finite(net.res_bus.at[index, "vm_pu"])}
                  for index, name in net.bus["name"].items()],
        "lines": [{"id": name, "loadingPercent": finite(net.res_line.at[index, "loading_percent"])}
                  for index, name in net.line["name"].items()],
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/simulate")
def simulate():
    if not request.is_json:
        return error("UNSUPPORTED_MEDIA_TYPE", "JSON required", 415)
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or not isinstance(payload.get("caseId"), str):
        return error("INVALID_INPUT", "Invalid input", 400)
    try:
        if payload["caseId"] == CASE_TWO:
            if payload.keys() - {"caseId", "loadFactor"}:
                raise ValueError("extra fields")
            return two_bus(payload.get("loadFactor", 1.0))
        if payload["caseId"] == CASE_THREE:
            if set(payload) != {"caseId", "loads"}:
                raise ValueError("invalid fields")
            return three_bus(payload["loads"])
        return error("UNKNOWN_CASE", "Unknown case", 404)
    except ValueError:
        return error("INVALID_INPUT", "Invalid input", 400)
    except Exception:
        app.logger.exception("Reference solver failed")
        return error("INTERNAL_ERROR", "Solver failed", 500)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=18080)
