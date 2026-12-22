"""Export visible events of the four own X-line DSH sessions only; redact credentials."""
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

TASK_ID = "S2-4号-X-20261220"
SESSIONS = {
    "session-278b345e-32be-4086-ab5a-f069ef50bb66": "project-manager.md",
    "985e79b2-0834-41db-b531-1e3e32508c4d": "requirements.md",
    "6c22f859-e64b-498f-b9f2-676fc774b3bd": "developer.md",
    "09320fa9-b7dc-4ae3-969e-acc448c0fb52": "tester.md",
}
SECRET_PATTERNS = [
    (re.compile(r"(?i)Bearer\s+[A-Za-z0-9._~+/-]{12,}"), "Bearer [REDACTED]"),
    (re.compile(r"\bsk-[A-Za-z0-9_-]{12,}"), "[REDACTED_API_KEY]"),
    (re.compile(r"\beyJ[A-Za-z0-9._-]{40,}"), "[REDACTED_JWT]"),
    (re.compile(r"(?i)([?&](?:token|access_token|password|secret)=)[^&\s\"']+"), r"\1[REDACTED]"),
    (re.compile(r"(?i)(\"(?:password|passwd|token|refreshToken|accessToken)\"\s*:\s*\")[^\"]+"), r"\1[REDACTED]"),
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


def export(path, session_id):
    events = decode(path)
    session = next(event for event in events if event.get("type") == "session")
    assert session["id"].startswith(session_id), (session["id"], session_id)
    descriptor = next((event.get("data", {}) for event in events if event.get("type") == "subagent/descriptor"), {})
    context = next((event.get("data", {}) for event in events if event.get("type") == "request/context"), {})
    preset = session.get("agentPreset", "unknown")
    role = descriptor.get("label") or preset
    out = [
        f"# DSH 会话导出 · {role}", "",
        f"- 任务 ID：`{TASK_ID}`（任务书标题 `S2-537762a-X`）",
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
        "- 来源：本次四角色自己的 DSH `session.v4.jsonl.zstd`，按会话 ID 精确选择。",
        "- 导出范围：实际用户/父 Agent 消息、助手可见正文、工具调用参数和工具实际结果。",
        "- 已排除：模型内部 reasoning/思考、传输握手、轮询/用量事件、系统提示和凭证；敏感模式已脱敏。",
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
    home = Path(os.environ["DSH_HOME"])
    sdir = Path(__file__).resolve().parent / "sessions"
    sdir.mkdir(parents=True, exist_ok=True)
    exported = []
    for session_id, filename in SESSIONS.items():
        matches = list((home / "sessions").glob(f"*/{session_id}/session.v4.jsonl.zstd"))
        if len(matches) != 1:
            raise SystemExit(f"session {session_id}: expected 1 file, got {len(matches)}")
        path = matches[0]
        preset, session, descriptor, context, markdown = export(path, session_id)
        output = sdir / filename
        output.write_text(markdown, encoding="utf-8")
        exported.append({
            "role": filename.removesuffix(".md"),
            "agentPreset": preset,
            "sessionId": session["id"],
            "parentSession": session.get("parentSession"),
            "label": descriptor.get("label"),
            "provider": descriptor.get("agentProvider") or context.get("provider"),
            "model": descriptor.get("agentModel") or context.get("model"),
            "reasoningEffort": descriptor.get("agentReasoningEffort"),
            "export": filename,
            "sourceSha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "visibleEventCount": sum(1 for line in markdown.splitlines() if line.startswith(("## 用户", "## 助手", "## 工具调用", "### 实际结果"))),
            "bytes": output.stat().st_size,
        })
    (sdir / "index.json").write_text(json.dumps({"taskId": TASK_ID, "sessions": exported}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"exported": len(exported), "roles": [x["role"] for x in exported], "events": [x["visibleEventCount"] for x in exported]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
