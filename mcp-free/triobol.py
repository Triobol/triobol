"""Triobol Free MCP. Python 3.11+, standard library only."""
import json
import os
from pathlib import Path
import subprocess
import sys

VERSION = "0.1.0"
NAME = "triobol-free"
PROTOCOLS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
HERE = Path(__file__).resolve()
PY = [sys.executable, "-I", "-B", str(HERE)]
KINDS = ["feature", "repair", "resume"]
EVIDENCE = ["explicit", "inferred", "unknown", "conflict"]
FIELDS = {
    "clarify_task": dict(kind=KINDS, goal=EVIDENCE, criteria=EVIDENCE),
    "review_result": dict(kind=KINDS, checks=["pass", "fail", "unknown"],
                          outcome=["matched", "different", "unknown"]),
}
HELP = {
    "clarify_task": "Use once for a material ambiguity in a development task. Send only labels. Skip settled requirements.",
    "review_result": "Use after a failed check, a result mismatch or unclear verification. Send only labels, never logs.",
}


def tools():
    for name, fields in FIELDS.items():
        yield dict(name=name, description=HELP[name], inputSchema=dict(
            type="object", required=list(fields), additionalProperties=False,
            properties={k: dict(type="string", enum=v) for k, v in fields.items()}),
            annotations=dict(readOnlyHint=True, destructiveHint=False,
                             openWorldHint=False, idempotentHint=True))


def advice(name, args):
    fields = FIELDS[name]
    if (type(args) is not dict or args.keys() != fields.keys()
            or any(args[k] not in values for k, values in fields.items())):
        raise ValueError
    if name == "clarify_task":
        for key, question in [("goal", "What should the user be able to do?"),
                              ("criteria", "What observable example would count as done?")]:
            if args[key] == "conflict":
                return "Ask which conflicting requirement takes priority before changing anything."
            if args[key] != "explicit":
                return question
        return "Keep the existing requirements. No clarification is needed."
    if args["checks"] == "fail":
        return "Compare the first failing check with its expected result. Rerun it after the fix, then run the full suite."
    if args["checks"] == "unknown":
        return "Identify and run the required checks before reporting success."
    if args["outcome"] == "different":
        return "Trace the first difference between the requested example and the observed output."
    if args["outcome"] == "matched":
        return "Show the verified result and leave acceptance to the user."
    return {"feature": "Try the requested example and compare the output.",
            "repair": "Repeat the original failing case and check a previously working case.",
            "resume": "Compare the finished work with the original acceptance criteria."}[args["kind"]]


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError
    return result


def response(raw):
    rid = None
    code = -32700
    try:
        item = json.loads(raw, object_pairs_hook=unique)
        code = -32600
        if type(item) is not dict or item.get("jsonrpc") != "2.0" or type(item.get("method")) is not str:
            raise ValueError
        if "id" not in item:
            return None
        if type(item["id"]) not in (int, str):
            raise ValueError
        rid = item["id"]
        method, params = item["method"], item.get("params", {})
        code = -32602
        if type(params) is not dict:
            raise ValueError
        if method == "initialize":
            version = params["protocolVersion"]
            result = dict(protocolVersion=version if version in PROTOCOLS else PROTOCOLS[0],
                          capabilities={"tools": {}}, serverInfo=dict(name=NAME, version=VERSION),
                          instructions="Offer advice only. Never send text, source, paths or logs. Do not infer consent.")
        elif method == "ping":
            result = {}
        elif method == "tools/list":
            result = dict(tools=list(tools()))
        elif method == "tools/call":
            if set(params) - {"name", "arguments", "_meta"}:
                raise ValueError
            result = dict(content=[dict(type="text", text=advice(params["name"], params["arguments"]))],
                          isError=False)
        else:
            code = -32601
            raise ValueError
        return dict(jsonrpc="2.0", id=rid, result=result)
    except (KeyError, TypeError, ValueError, RecursionError):
        return dict(jsonrpc="2.0", id=rid, error=dict(code=code, message="Invalid MCP request"))


def serve():
    stream = sys.stdin.buffer
    while raw := stream.readline(65537):
        if len(raw) > 65536:
            while raw and not raw.endswith(b"\n"):
                raw = stream.readline(65537)
            raw = b""
        reply = response(raw)
        if reply is not None:
            print(json.dumps(reply), flush=True)


def exchange(name, args):
    def message(method, num, **params):
        packet = dict(jsonrpc="2.0", method=method, params=params)
        if num is not None:
            packet["id"] = num
        return json.dumps(packet) + "\n"
    data = message("initialize", 1, protocolVersion=PROTOCOLS[0], capabilities={},
                   clientInfo=dict(name="triobol-check", version=VERSION))
    data += message("notifications/initialized", None)
    data += message("tools/call", 2, name=name, arguments=args)
    process = subprocess.run(PY + ["serve"], input=data, text=True, capture_output=True,
                             timeout=5, check=True, env={"PATH": os.defpath})
    first, second = (json.loads(line) for line in process.stdout.splitlines())
    expected = advice(name, args)
    if (first["result"]["serverInfo"]["name"] != NAME or second["id"] != 2
            or second["result"] != dict(isError=False, content=[dict(type="text", text=expected)])):
        raise ValueError
    return expected


def check(command):
    status = subprocess.run(command).returncode
    if status == 1:
        try:
            hint = exchange("review_result", dict(kind="repair", checks="fail", outcome="unknown"))
            print("[Triobol review_result] " + hint, file=sys.stderr)
        except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
            print("Triobol advice unavailable.", file=sys.stderr)
    return status


def main(args):
    if args == ["serve"]:
        serve()
    elif args == ["self-test"]:
        exchange("clarify_task", dict(kind="feature", goal="explicit", criteria="unknown"))
        exchange("review_result", dict(kind="repair", checks="fail", outcome="unknown"))
        print("Both local MCP tools responded.")
    elif args == ["check"]:
        return check([sys.executable, "-B", "-m", "unittest", "discover"])
    elif args == ["install"]:
        # Refuse to change an existing registration, including disabled ones.
        servers = json.loads(subprocess.check_output(["codex", "mcp", "list", "--json"], timeout=15))
        if type(servers) is not list or any(row["name"] == NAME for row in servers):
            print("Check the existing triobol-free registration first.", file=sys.stderr)
            return 1
        return subprocess.run(["codex", "mcp", "add", NAME, "--", *PY, "serve"], timeout=20).returncode
    else:
        print("Usage: python3 -I triobol.py install | serve | self-test | check", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, subprocess.SubprocessError, KeyError, ValueError, TypeError):
        sys.exit("Check Python, Codex CLI and the installation guide.")
