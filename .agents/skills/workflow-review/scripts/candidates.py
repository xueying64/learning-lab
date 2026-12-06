#!/usr/bin/env python3
"""A small local register for evidence and user dispositions; no external writes."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import tempfile


def now():
    return datetime.now(timezone.utc).isoformat()


class Register:
    def __init__(self, root):
        self.directory = Path(root).resolve() / ".learning-lab"
        self.path = self.directory / "workflow-candidates.json"

    @contextmanager
    def locked(self):
        self.directory.mkdir(parents=True, exist_ok=True, mode=0o700)
        fd = os.open(self.directory / "workflow-candidates.lock", os.O_CREAT | os.O_RDWR, 0o600)
        with os.fdopen(fd, "a+") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            data = json.loads(self.path.read_text()) if self.path.exists() else {"version": 1, "candidates": {}}
            yield data
            fd, temporary = tempfile.mkstemp(prefix=".candidates-", dir=self.directory)
            try:
                with os.fdopen(fd, "w") as out:
                    json.dump(data, out, ensure_ascii=False, indent=2)
                    out.write("\n")
                    out.flush()
                    os.fsync(out.fileno())
                os.replace(temporary, self.path)
                directory_fd = os.open(self.directory, os.O_RDONLY)
                try:
                    os.fsync(directory_fd)
                finally:
                    os.close(directory_fd)
            finally:
                if os.path.exists(temporary):
                    os.unlink(temporary)

    def observe(self, key, summary, destination, evidence, material_change=False):
        if not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", key):
            raise ValueError("Invalid candidate ID")
        if destination not in {"skill", "existing-skill", "agents", "script", "session"}:
            raise ValueError("Invalid destination")
        if not summary.strip() or not evidence.strip():
            raise ValueError("Summary and concrete evidence required")
        with self.locked() as data:
            candidate = data["candidates"].setdefault(key, {
                "id": key, "summary": summary, "destination": destination, "status": "proposed",
                "evidence": [], "history": [], "reconsider": False,
            })
            if candidate["summary"] != summary or candidate["destination"] != destination:
                raise ValueError("Stable ID already has a different meaning; use a new ID for a changed proposal")
            if evidence not in [item["reference"] for item in candidate["evidence"]]:
                candidate["evidence"].append({"reference": evidence, "at": now(), "material_change": material_change})
                if material_change and candidate["status"] in {"dismissed", "deferred"}:
                    candidate["reconsider"] = True
            return candidate

    def decide(self, key, status, reason):
        if status not in {"accepted", "deferred", "dismissed", "covered"} or not reason.strip():
            raise ValueError("Valid disposition and actual decision/reference required")
        with self.locked() as data:
            if key not in data["candidates"]:
                raise ValueError("Unknown candidate")
            candidate = data["candidates"][key]
            candidate["history"].append({"previous": candidate["status"], "status": status, "reason": reason, "at": now()})
            candidate.update(status=status, reconsider=False)
            return candidate

    def list(self, include_all=False):
        with self.locked() as data:
            return [c for c in data["candidates"].values() if include_all or c["status"] == "proposed" or c["reconsider"]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".")
    subs = parser.add_subparsers(dest="command", required=True)
    observe = subs.add_parser("observe")
    for name in ("id", "summary", "destination", "evidence"):
        observe.add_argument(f"--{name}", required=True)
    observe.add_argument("--material-change", action="store_true")
    decide = subs.add_parser("decide")
    for name in ("id", "status", "reason"):
        decide.add_argument(f"--{name}", required=True)
    subs.add_parser("list").add_argument("--all", action="store_true")
    args = parser.parse_args()
    register = Register(args.root)
    try:
        if args.command == "observe":
            result = register.observe(args.id, args.summary, args.destination, args.evidence, args.material_change)
        elif args.command == "decide":
            result = register.decide(args.id, args.status, args.reason)
        else:
            result = register.list(args.all)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, OSError) as error:
        parser.exit(2, f"Error: {error}\n")


if __name__ == "__main__":
    main()
