"""
interactive_api_session.py

A small interactive CLI to exercise the `book_appointment` endpoint in
`interactive_appointment_agent.py`.

Features:
- Start/stop the FastAPI server (runs `interactive_appointment_agent.py` in a subprocess).
- Prompt for required appointment fields, with commands to set/show/send.
- Validate required fields and POST JSON to http://127.0.0.1:8080/book_appointment.
- Uses only Python stdlib (no extra deps).

Usage: python interactive_api_session.py

"""
from __future__ import annotations
import json
import os
import sys
import subprocess
import threading
import time
from typing import Dict, Any, Optional
from urllib import request, error

WORKDIR = os.path.dirname(os.path.abspath(__file__))
API_URL = "http://127.0.0.1:8080/book_appointment"
SERVER_MODULE = "interactive_appointment_agent.py"

REQUIRED_FIELDS = [
    "first_name",
    "last_name",
    "email",
    "phone",
    "dob",
    "reason",
    "appointment_date",
    "appointment_time",
]

SERVER_PROCESS: Optional[subprocess.Popen] = None


def start_server() -> None:
    global SERVER_PROCESS
    if SERVER_PROCESS is not None and SERVER_PROCESS.poll() is None:
        print("Server already running (started by this script).")
        return
    server_path = os.path.join(WORKDIR, SERVER_MODULE)
    if not os.path.exists(server_path):
        print(f"Could not find server module at {server_path}. Make sure file exists.")
        return
    # Start with unbuffered output so you can see logs in console if desired
    SERVER_PROCESS = subprocess.Popen([sys.executable, server_path], cwd=WORKDIR)
    print(f"Started server (pid={SERVER_PROCESS.pid}). Give it a moment to boot...")
    # Wait briefly and probe
    for i in range(10):
        if is_server_running():
            print("Server responding.")
            return
        time.sleep(0.5)
    print("Server did not respond within a few seconds. Check server logs or start it manually.")


def stop_server() -> None:
    global SERVER_PROCESS
    if SERVER_PROCESS is None:
        print("No server process started by this script.")
        return
    if SERVER_PROCESS.poll() is None:
        SERVER_PROCESS.terminate()
        try:
            SERVER_PROCESS.wait(timeout=5)
        except Exception:
            SERVER_PROCESS.kill()
    print("Server stopped.")
    SERVER_PROCESS = None


def is_server_running() -> bool:
    try:
        req = request.Request(API_URL.replace("/book_appointment", "/"))
        with request.urlopen(req, timeout=1) as r:
            return True
    except Exception:
        return False


def http_post_json(url: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    data = json.dumps(payload).encode("utf-8")
    req = request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with request.urlopen(req, timeout=10) as resp:
            body = resp.read().decode("utf-8")
            try:
                return json.loads(body)
            except Exception:
                return {"raw_response": body}
    except error.HTTPError as he:
        try:
            body = he.read().decode("utf-8")
            return {"status": he.code, "body": body}
        except Exception:
            return {"status": he.code, "error": str(he)}
    except Exception as e:
        return {"error": str(e)}


def prompt_fill_fields(defaults: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    payload = {k: "" for k in REQUIRED_FIELDS}
    if defaults:
        payload.update({k: v for k, v in defaults.items() if k in payload})

    print("\nFill appointment fields. Leave blank to keep current value. Type '/help' for commands.")
    while True:
        for key in REQUIRED_FIELDS:
            cur = payload.get(key, "") or ""
            val = input(f"{key.replace('_', ' ').title()} [{cur}]: ").strip()
            if val.startswith("/"):
                # treat as command
                handle_command_inline(val, payload)
                break
            if val != "":
                payload[key] = val
        else:
            # finished the loop without break
            return payload


def handle_command_inline(cmd: str, payload: Dict[str, Any]) -> None:
    c = cmd.strip().lower()
    if c == "/show":
        print(json.dumps(payload, indent=2))
    elif c == "/help":
        print("Inline commands while filling fields:\n  /show  - show current payload\n  /quit  - abort filling\n  /help  - this message")
    elif c == "/quit":
        raise KeyboardInterrupt("User aborted filling fields")
    else:
        print("Unknown inline command. Type /help for help.")


def validate_payload(payload: Dict[str, Any]) -> list:
    missing = []
    for f in REQUIRED_FIELDS:
        v = payload.get(f)
        if v is None or (isinstance(v, str) and v.strip() == ""):
            missing.append(f)
    return missing


def repl():
    print("Interactive Appointment API Session")
    print("Type 'help' for a list of commands.")

    payload: Dict[str, Any] = {k: "" for k in REQUIRED_FIELDS}

    while True:
        try:
            cmd = input("> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting.")
            break

        if not cmd:
            continue
        parts = cmd.split()
        cmdroot = parts[0].lower()

        if cmdroot in ("quit", "exit"):
            break

        if cmdroot == "help":
            print("Commands:\n  start-server   Start the FastAPI server (runs interactive_appointment_agent.py)\n  stop-server    Stop the server started by this script\n  status         Show server status (is it responding?)\n  fill           Interactively fill all required fields\n  set <field> <value>   Set a single field (e.g. set email me@example.com)\n  show           Show current payload JSON\n  sample         Load a sample payload (for quick testing)\n  send           Validate and POST to the API\n  quit/exit      Exit this session\n")
            continue

        if cmdroot == "start-server":
            start_server()
            continue

        if cmdroot == "stop-server":
            stop_server()
            continue

        if cmdroot == "status":
            running = is_server_running()
            print("Server responding:" , running)
            continue

        if cmdroot == "fill":
            try:
                payload = prompt_fill_fields(payload)
            except KeyboardInterrupt:
                print("Filling aborted.")
            continue

        if cmdroot == "set":
            if len(parts) < 3:
                print("Usage: set <field> <value>")
                continue
            field = parts[1]
            if field not in REQUIRED_FIELDS:
                print(f"Unknown field '{field}'. Allowed: {', '.join(REQUIRED_FIELDS)}")
                continue
            value = " ".join(parts[2:])
            payload[field] = value
            print(f"Set {field} = {value}")
            continue

        if cmdroot == "show":
            print(json.dumps(payload, indent=2))
            continue

        if cmdroot == "sample":
            payload = {
                "first_name": "Jane",
                "last_name": "Doe",
                "email": "jane.doe@example.com",
                "phone": "555-1234",
                "dob": "1990-01-01",
                "reason": "Consultation",
                "appointment_date": "2025-12-20",
                "appointment_time": "10:00",
            }
            print("Loaded sample payload.")
            continue

        if cmdroot == "send":
            missing = validate_payload(payload)
            if missing:
                print("Missing required fields:", ", ".join(missing))
                print("Use 'fill' or 'set' to provide them, or 'sample' to load test data.")
                continue
            print("Sending payload to", API_URL)
            print(json.dumps(payload, indent=2))
            resp = http_post_json(API_URL, payload)
            print("Response:\n", json.dumps(resp, indent=2))
            continue

        print("Unknown command. Type 'help' for commands.")


if __name__ == "__main__":
    try:
        repl()
    finally:
        # ensure we clean up server if we started it
        if SERVER_PROCESS is not None and SERVER_PROCESS.poll() is None:
            try:
                SERVER_PROCESS.terminate()
            except Exception:
                pass
