"""Export visible DSH session messages and tool evidence; deliberately omit model reasoning."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


TASK_ID = "B1-DSH-20261215"
ROLE_FILES = {
    "project-manager": "project-manager.md",
    "requirements-analyst": "requirements.md",
    "developer": "developer.md",
    "test-engineer": "tester.md",
}
SECRET_PATTERNS = [
    (re.compile(r"(?i)Bearer\s+[A-Za-z0-9._~+/-]{12,}"), "Bearer [REDACTED]"),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{12,}"), "[REDACTED_API_KEY]"),
    (re.compile(r"\beyJ[A-Za-z0-9._-]{40,}"), "[REDACTED_JWT]"),
]


def redact(text):
    for pattern, replacement in SECRET_PATTERNS:
        text = pattern.sub(replacement, text)
    return text


def decode(path):
    raw = subprocess.check_output(["zstd", "-dc", str(path)], stderr=subprocess.DEVNULL)
    return [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]


def json_block(value):
    if isinstance(value, str):
        try:
            value = json.loads(value)
        except json.JSONDecodeError:
            return value
    return json.dumps(value, ensure_ascii=False, indent=2)


def fence(text, language="text"):
    text = redact(text).rstrip()
    fence_text = "````" if "```" in text else "```"
    return f"{fence_text}{language}\n{text}\n{fence_text}\n"


def export(path, task_id):
    events = decode(path)
    session = next(event for event in events if event.get("type") == "session")
    descriptor = next((event.get("data", {}) for event in events if event.get("type") == "subagent/descriptor"), {})
    context = next((event.get("data", {}) for event in events if event.get("type") == "request/context"), {})
    preset = session.get("agentPreset", "unknown")
    role = descriptor.get("label") or preset
    out = [
        f"# DSH 会话导出 · {role}",
        "",
        f"- 任务 ID：`{task_id}`",
        f"- 主会话/子会话 ID：`{session['id']}`",
        f"- Agent 预设：`{preset}`",
    ]
    if session.get("parentSession"):
        out.append(f"- 父会话：`{session['parentSession']}`")
    if descriptor:
        out.append(f"- 子角色标签：{descriptor.get('label', '')}")
        out.append(f"- 模型：`{descriptor.get('agentModel', '')}`；推理等级：`{descriptor.get('agentReasoningEffort', '')}`")
    else:
        out.append(f"- 模型提供方：`{context.get('provider', '')}`；模型：`{context.get('model', '')}`")
    out += [
        f"- 工作目录：`{session.get('cwd', '')}`",
        "- 来源：DSH `session.v4.jsonl.zstd`。",
        "- 导出范围：实际用户/父 Agent 消息、助手可见正文、工具调用参数和工具实际结果。",
        "- 已排除：模型内部 reasoning/思考、传输握手、轮询/用量事件、系统提示和凭证。",
        "",
    ]
    pending = {}
    for event in events:
        kind = event.get("type")
        data = event.get("data", {})
        if kind == "user/message":
            blocks = [block.get("text", "") for block in data.get("content", []) if block.get("type") == "text"]
            text = "\n\n".join(filter(None, blocks)).strip()
            if text:
                out += ["## 用户 / 父 Agent 输入", "", redact(text), ""]
        elif kind == "assistant/message":
            message = data.get("message", {})
            blocks = [block.get("text", "") for block in message.get("content", []) if block.get("type") == "text"]
            text = "\n\n".join(filter(None, blocks)).strip()
            if text:
                out += ["## 助手可见结论", "", redact(text), ""]
        elif kind == "tool/call":
            call_id = data.get("callId", "")
            name = data.get("name", "")
            pending[call_id] = name
            out += [f"## 工具调用 · `{name}`", "", f"调用 ID：`{call_id}`", "", fence(json_block(data.get("arguments", "")))]
        elif kind == "tool/result":
            message = data.get("message", {})
            source = message.get("source", {})
            call_id = source.get("callId") or message.get("toolCallId") or ""
            name = pending.get(call_id, "unknown")
            text = "\n".join(block.get("text", "") for block in message.get("content", []) if block.get("type") == "text")
            out += [f"### 实际结果 · `{name}` · `{call_id}`", "", fence(text)]
    return preset, session, descriptor, context, "\n".join(out)


def main():
    root = Path(sys.argv[1]).expanduser()
    destination = Path(sys.argv[2]).resolve()
    task_id = sys.argv[3] if len(sys.argv) > 3 else TASK_ID
    allowed_sessions = set(sys.argv[4].split(",")) if len(sys.argv) > 4 else None
    destination.mkdir(parents=True, exist_ok=True)
    exported = []
    for path in sorted(root.glob("*/session.v4.jsonl.zstd")):
        source_text = subprocess.check_output(["zstd", "-dc", str(path)], stderr=subprocess.DEVNULL).decode("utf-8")
        if task_id not in source_text:
            continue
        preset, session, descriptor, context, markdown = export(path, task_id)
        if preset not in ROLE_FILES:
            continue
        if allowed_sessions is not None and session["id"] not in allowed_sessions:
            continue
        output = destination / ROLE_FILES[preset]
        output.write_text(markdown, encoding="utf-8")
        exported.append({
            "role": ROLE_FILES[preset].removesuffix(".md"),
            "agentPreset": preset,
            "sessionId": session["id"],
            "parentSession": session.get("parentSession"),
            "label": descriptor.get("label"),
            "provider": descriptor.get("agentProvider") or context.get("provider"),
            "model": descriptor.get("agentModel") or context.get("model"),
            "reasoningEffort": descriptor.get("agentReasoningEffort"),
            "export": output.name,
            "sourceSha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "visibleEventCount": sum(1 for line in markdown.splitlines() if line.startswith(("## 用户", "## 助手", "## 工具调用", "### 实际结果"))),
        })
    expected = set(ROLE_FILES)
    found = {item["agentPreset"] for item in exported}
    if found != expected:
        raise SystemExit(f"missing roles: {sorted(expected-found)}")
    (destination / "index.json").write_text(json.dumps({"taskId": task_id, "sessions": exported}, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"exported": len(exported), "destination": str(destination)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
