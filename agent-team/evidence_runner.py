"""Local evidence and TDD stage gate. Does not sandbox DSH itself."""
import argparse, hashlib, json, subprocess, time, sys
from pathlib import Path


def fingerprint(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file() and "__pycache__" not in p.parts}


def save(root, state, event):
    root.mkdir(parents=True, exist_ok=True)
    with (root / "events.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(dict(time=time.time(), **event), ensure_ascii=False) + "\n")
    (root / "state.json").write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def run_gate(root, state, phase):
    if phase == "red" and state["stage"] != "requirements":
        raise ValueError("Red requires approved requirements")
    if phase == "green" and state["stage"] not in ("red", "retry"):
        raise ValueError("Green requires red or admitted retry")
    workspace = Path(state["workspace"])
    before = fingerprint(workspace / state["tests"])
    if not before:
        raise ValueError("No test files found")
    if phase == "green" and before != state["test_hashes"]:
        raise ValueError("Frozen tests changed; human review required")
    number = state.get("runs", 0) + 1
    start = time.monotonic()
    prefix = root / f"{number:02d}-{phase}"
    timed_out = False
    launch_error = None
    with prefix.with_suffix(".stdout.txt").open("wb") as out, prefix.with_suffix(".stderr.txt").open("wb") as err:
        try:
            result = subprocess.run(state["command"], cwd=workspace, stdout=out, stderr=err,
                                    timeout=state["timeout"], shell=False)
            exit_code = result.returncode
        except subprocess.TimeoutExpired:
            exit_code, timed_out = None, True
        except OSError as exc:
            exit_code, launch_error = None, str(exc)
            err.write(str(exc).encode("utf-8"))
    state["runs"] = number
    event = dict(kind="test", phase=phase, command=state["command"], cwd=str(workspace),
                 exit_code=exit_code, timeout=timed_out, launch_error=launch_error, seconds=round(time.monotonic()-start, 3),
                 stdout=prefix.with_suffix(".stdout.txt").name, stderr=prefix.with_suffix(".stderr.txt").name)
    changed = before != fingerprint(workspace / state["tests"])
    if timed_out or changed or launch_error:
        state["stage"] = "blocked"
    elif phase == "red":
        state["stage"] = "red-review" if exit_code != 0 else "blocked"
        state["test_hashes"] = before
    else:
        state["stage"] = "human-review" if exit_code == 0 else "failed"
    save(root, state, event)
    return event



def artifact_hashes(state, manifest):
    workspace = Path(state["workspace"]).resolve()
    evidence = Path(state["evidence"]).resolve()
    if not isinstance(manifest, list) or not manifest:
        raise ValueError("Manifest must be a nonempty JSON list of absolute file paths")
    result = {}
    for item in manifest:
        path = Path(item).resolve()
        if not (path.is_relative_to(workspace) or path.is_relative_to(evidence)):
            raise ValueError("Artifact outside task scope")
        if not path.is_file() or path.stat().st_size == 0:
            raise ValueError("Missing or empty artifact: " + str(path))
        if path.name in ("state.json", "events.jsonl", "report.md"):
            raise ValueError("Runner bookkeeping cannot serve as role deliverable")
        result[str(path)] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def write_report(root, state):
    events = [json.loads(line) for line in (root / "events.jsonl").read_text(encoding="utf-8").splitlines()]
    rows = ["# Run report", "", "Stage: " + state["stage"], "Repair rounds: " + str(state["retries"]), "",
            "|Phase|Exit|Timeout|Seconds|Evidence|", "|---|---|---|---|---|"]
    for e in events:
        if e["kind"] == "test":
            rows.append(f"|{e['phase']}|{e['exit_code']}|{e['timeout']}|{e['seconds']}|{e['stdout']}, {e['stderr']}|")
    rows += ["", "## Rejections and execution failures"]
    for e in events:
        if e["kind"] == "rejection": rows.append("- " + e["action"] + ": " + e["reason"].replace("\n", " "))
        if e["kind"] == "test" and e.get("launch_error"): rows.append("- Launch error: " + e["launch_error"])
    rows += ["", "## Verified role deliveries"]
    for role, files in state.get("deliveries", {}).items():
        rows.append("- " + role + ": " + str(len(files)) + " files (existence/hash checked, semantic quality requires review)")
    rows += ["", "Scope: runner operations and explicitly supplied handoffs only; full DSH session export and tool isolation are not integrated. Final acceptance requires human review."]
    (root / "report.md").write_text("\n".join(rows) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["init", "requirements", "red", "confirm-red", "green", "retry", "handoff", "report", "status", "deliver", "finalize"])
    ap.add_argument("--evidence", required=True)
    ap.add_argument("--workspace")
    ap.add_argument("--tests", default="tests")
    ap.add_argument("--timeout", type=int, default=120)
    ap.add_argument("--note", default="")
    ap.add_argument("--file")
    ap.add_argument("--role", choices=["requirements", "developer", "tester"])
    ap.add_argument("--command", nargs=argparse.REMAINDER)
    args = ap.parse_args()
    root = Path(args.evidence).resolve()
    state_path = root / "state.json"
    if args.action == "init":
        if state_path.exists(): raise ValueError("Run already exists")
        if not args.workspace or not args.command: raise ValueError("Workspace and command required")
        workspace = Path(args.workspace).resolve()
        testpath = (workspace / args.tests).resolve()
        if not testpath.is_relative_to(workspace): raise ValueError("Tests outside workspace")
        if args.timeout <= 0: raise ValueError("Timeout must be positive")
        state = dict(stage="initialized", workspace=str(workspace), tests=args.tests,
                     command=args.command, timeout=args.timeout, retries=0, runs=0, evidence=str(root), deliveries={})
        save(root, state, dict(kind="init"))
    else:
        state = json.loads(state_path.read_text(encoding="utf-8"))
        state.setdefault("evidence", str(root))
        if state.get("finalized") and args.action not in ("status", "report", "finalize"):
            raise ValueError("Run finalized; late messages do not reopen delivery")
        if args.action in ("red", "green"):
            run_gate(root, state, args.action)
        elif args.action in ("requirements", "confirm-red", "retry"):
            expected = dict(requirements="initialized", **{"confirm-red":"red-review", "retry":"failed"})
            if state["stage"] != expected[args.action]: raise ValueError("Invalid stage transition")
            if not args.note.strip(): raise ValueError("Explicit review reason required")
            if args.action == "retry":
                if state["retries"] >= 2: raise ValueError("Two repair rounds exhausted; stop for human review")
                state["retries"] += 1
            state["stage"] = dict(requirements="requirements", **{"confirm-red":"red", "retry":"retry"})[args.action]
            save(root, state, dict(kind=args.action, note=args.note))
        elif args.action == "handoff":
            if not args.file: raise ValueError("Raw message file required")
            message = Path(args.file).read_text(encoding="utf-8")
            save(root, state, dict(kind="handoff", text=message, note=args.note))
        elif args.action == "deliver":
            if not args.role or not args.file: raise ValueError("Role and manifest file required")
            if state["stage"] != "human-review": raise ValueError("Deliveries require passing green tests")
            manifest = json.loads(Path(args.file).read_text(encoding="utf-8-sig"))
            hashes = artifact_hashes(state, manifest)
            state.setdefault("deliveries", {})[args.role] = hashes
            save(root, state, dict(kind="delivery", role=args.role, artifacts=hashes))
        elif args.action == "finalize":
            if not state.get("finalized"):
                if state["stage"] != "human-review": raise ValueError("Passing green tests required")
                if set(state.get("deliveries", {})) != {"requirements", "developer", "tester"}:
                    raise ValueError("Three verified role deliveries required")
                for hashes in state["deliveries"].values():
                    if artifact_hashes(state, list(hashes)) != hashes:
                        raise ValueError("Delivered artifacts changed; verify again")
                if fingerprint(Path(state["workspace"]) / state["tests"]) != state["test_hashes"]:
                    raise ValueError("Frozen tests changed")
                state["stage"] = "ready-for-human"
                state["finalized"] = True
                save(root, state, dict(kind="finalized"))
            write_report(root, state)
        elif args.action == "report":
            write_report(root, state)
    print(json.dumps(state, ensure_ascii=False))

if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        # Rejected commands append evidence without overwriting state.
        try:
            root = Path(sys.argv[sys.argv.index("--evidence") + 1]).resolve()
            if (root / "state.json").exists():
                state = json.loads((root / "state.json").read_text(encoding="utf-8"))
                with (root / "events.jsonl").open("a", encoding="utf-8") as f:
                    f.write(json.dumps(dict(time=time.time(), kind="rejection", action=sys.argv[1], reason=str(exc)), ensure_ascii=False) + "\n")
                write_report(root, state)
        except (ValueError, OSError, IndexError):
            pass
        print("REJECTED: " + str(exc), file=sys.stderr)
        sys.exit(2)

