#!/usr/bin/env python3
"""Local review/receipt journal. Never makes network requests or proves consent."""

import argparse
from contextlib import contextmanager
from copy import deepcopy
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import urlparse
import uuid


DATABASES = {"learning_goals", "builds", "practice", "reading", "learning_log"}
TITLES = dict(zip(
    ("learning_goals", "builds", "practice", "reading", "learning_log"),
    ("Goal", "Build", "Exercise", "Resource", "Entry"),
))


def now():
    return datetime.now(timezone.utc).isoformat()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def atomic_write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    fd, temp = tempfile.mkstemp(prefix=".journal-", dir=path.parent)
    try:
        with os.fdopen(fd, "w") as handle:
            json.dump(value, handle, indent=2, ensure_ascii=False, allow_nan=False)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, path)
        directory_fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(directory_fd)
        finally:
            os.close(directory_fd)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)


def notion_target(value):
    if not isinstance(value, str):
        return False
    try:
        uuid.UUID(value)
        return True
    except ValueError:
        url = urlparse(value)
        host = url.hostname or ""
        allowed = host in {"notion.so", "www.notion.so", "app.notion.com", "notion.com", "www.notion.com"} or host.endswith(".notion.site")
        return url.scheme == "https" and allowed and bool(url.path.strip("/")) and not url.username


def normalize(proposal, session_id):
    require(isinstance(proposal, dict), "Draft must be an object")
    require(set(proposal) == {"summary", "side_topics", "operations"},
            "Draft keys must be summary, side_topics, operations")
    require(isinstance(proposal["summary"], str) and proposal["summary"].strip(), "Summary required")
    require(isinstance(proposal["side_topics"], list), "side_topics must be a list")
    for topic in proposal["side_topics"]:
        require(isinstance(topic, dict) and set(topic) == {"topic", "disposition", "reason"}, "Invalid side topic")
        require(all(isinstance(v, str) and v.strip() for v in topic.values()), "Side-topic values must be text")
        require(topic["disposition"] in {"include", "separate", "omit"}, "Invalid side-topic disposition")
    require(isinstance(proposal["operations"], list) and proposal["operations"], "At least one operation required")
    result = deepcopy(proposal)
    seen = set()
    for op in result["operations"]:
        require(isinstance(op, dict), "Operation must be an object")
        require(set(op) <= {"id", "kind", "database", "target", "properties", "content", "reconcile"}, "Unknown operation field")
        key = op.get("id", "")
        require(isinstance(key, str) and re.fullmatch(r"[a-z][a-z0-9-]{0,63}", key), "Invalid operation ID")
        require(key not in seen, "Duplicate operation ID")
        seen.add(key)
        require(op.get("database") in DATABASES, "Unknown database")
        require(op.get("kind") in {"create", "update"}, "Unknown operation kind")
        require(isinstance(op.get("properties", {}), dict), "Properties must be an object")
        require(isinstance(op.get("content", ""), str), "Content must be text")
        op.setdefault("properties", {})
        op.setdefault("content", "")
        if op["kind"] == "update":
            require(notion_target(op.get("target")), "Update requires a Notion page target")
            require("reconcile" not in op, "Updates reconcile by target")
            require(bool(op["properties"] or op["content"]), "Empty update")
        else:
            require("target" not in op, "Creates must not have a target")
            title = op["properties"].get(TITLES[op["database"]])
            require(isinstance(title, str) and title.strip(), "Create requires the database title property")
            if op["database"] == "learning_log":
                op["properties"]["Session ID"] = f"{session_id}:{key}"
                op["reconcile"] = {"property": "Session ID", "value": f"{session_id}:{key}"}
            else:
                match = op.get("reconcile")
                require(isinstance(match, dict) and set(match) == {"property", "value"}, "Non-log create requires reconciliation identity")
                require(all(isinstance(v, str) and v.strip() for v in match.values()), "Reconciliation identity must be text")
                require(op["properties"].get(match["property"]) == match["value"], "Reconciliation identity must equal an approved property")
    digest(result)  # Reject non-finite JSON values before saving.
    return result


class Journal:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.directory = self.root / ".learning-lab" / "sessions"

    def path(self, session_id):
        require(str(uuid.UUID(session_id)) == session_id, "Use a canonical session UUID")
        return self.directory / f"{session_id}.json"

    def start(self, intention, specification):
        require(intention.strip(), "Learning intention required")
        spec = (self.root / specification).resolve()
        require(spec.is_relative_to(self.root / "specifications") and spec.is_file(), "Existing task specification required")
        session_id = str(uuid.uuid4())
        baseline = {}
        for name, args in (("head", ["rev-parse", "HEAD"]), ("status", ["status", "--short"])):
            result = subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True)
            baseline[name] = result.stdout.strip() if result.returncode == 0 else None
        state = {"version": 1, "session_id": session_id, "created_at": now(), "intention": intention,
                 "specification": str(spec.relative_to(self.root)), "baseline": baseline,
                 "status": "started", "draft": None, "revision": None, "approval": None,
                 "started_writes": False, "operations": {}, "events": []}
        atomic_write(self.path(session_id), state)
        return state

    @contextmanager
    def locked(self, session_id):
        path = self.path(session_id)
        require(path.is_file(), "Session not found")
        lock_fd = os.open(path.with_suffix(".lock"), os.O_CREAT | os.O_RDWR, 0o600)
        with os.fdopen(lock_fd, "a+") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            state = json.loads(path.read_text())
            if state["draft"] is not None:
                require(digest(state["draft"]) == state["revision"], "Stored draft changed outside the review workflow")
            yield state
            atomic_write(path, state)

    def draft(self, session_id, proposal):
        with self.locked(session_id) as state:
            require(not state["started_writes"], "Draft frozen after first write intent; create a correction session")
            draft = normalize(proposal, session_id)
            revision = digest(draft)
            if revision != state["revision"]:
                state.update(draft=draft, revision=revision, approval=None, status="awaiting_review")
                state["operations"] = {op["id"]: {"status": "ready"} for op in draft["operations"]}
                state["events"].append({"type": "draft", "revision": revision, "at": now()})
            return state

    def approve(self, session_id, revision, evidence):
        with self.locked(session_id) as state:
            require(state["draft"] is not None and state["revision"] == revision, "Approval hash does not match the current draft")
            require(not state["started_writes"], "Approval cannot change after writes begin")
            require(evidence.strip(), "Actual user approval evidence required")
            state["approval"] = {"revision": revision, "evidence": evidence, "at": now()}
            state["status"] = "approved"
            state["events"].append({"type": "approval", **state["approval"]})
            return state

    def check_approval(self, state):
        require(state["draft"] is not None and state["approval"] is not None, "User review/approval required")
        require(state["approval"]["revision"] == state["revision"], "Stale approval")

    def plan(self, session_id):
        with self.locked(session_id) as state:
            self.check_approval(state)
            return {"session_id": session_id, "revision": state["revision"], "status": state["status"],
                    "operations": [{**op, "journal": state["operations"][op["id"]]} for op in state["draft"]["operations"]
                                   if state["operations"][op["id"]]["status"] != "done"]}

    def begin(self, session_id, operation):
        with self.locked(session_id) as state:
            self.check_approval(state)
            require(not any(v["status"] == "pending" for v in state["operations"].values()), "Pending remote outcome: reconcile before more writes")
            remaining = [op for op in state["draft"]["operations"] if state["operations"][op["id"]]["status"] != "done"]
            require(remaining and remaining[0]["id"] == operation, "Only the next unfinished operation may begin")
            state["operations"][operation] = {"status": "pending", "begun_at": now()}
            state["started_writes"] = True
            state["status"] = "syncing"
            state["events"].append({"type": "begin", "operation": operation, "at": now()})
            return remaining[0]

    def resolve(self, session_id, operation, outcome, url, evidence):
        with self.locked(session_id) as state:
            self.check_approval(state)
            require(state["operations"].get(operation, {}).get("status") == "pending", "Operation is not pending")
            require(evidence.strip(), "Remote outcome evidence required")
            require(outcome in {"applied", "not-applied"}, "Invalid outcome")
            if outcome == "applied":
                require(notion_target(url) and url.startswith("https://"), "Verified Notion result URL required")
                state["operations"][operation] = {"status": "done", "url": url, "evidence": evidence, "at": now()}
            else:
                require(not url, "not-applied cannot have a result URL")
                state["operations"][operation] = {"status": "ready"}
            state["events"].append({"type": "resolution", "operation": operation, "outcome": outcome,
                                    "url": url, "evidence": evidence, "at": now()})
            state["status"] = "synced" if all(v["status"] == "done" for v in state["operations"].values()) else "approved"
            return state

    def status(self, session_id):
        with self.locked(session_id) as state:
            return deepcopy(state)


def render(state):
    require(state["draft"] is not None, "No draft yet")
    draft = state["draft"]
    lines = [f"# Learning review: {state['session_id']}", "", f"Revision: `{state['revision']}`", "",
             draft["summary"], "", "## Side discussions"]
    lines += [f"- {t['topic']}: **{t['disposition']}** — {t['reason']}" for t in draft["side_topics"]] or ["None."]
    for op in draft["operations"]:
        lines += ["", f"## {op['id']}: {op['kind']} in {op['database']}", "",
                  "````json", json.dumps({k: v for k, v in op.items() if k != "content"}, indent=2, ensure_ascii=False), "````", "",
                  op["content"] or "(No content change.)"]
    lines += ["", "Review all proposed changes. No Notion writes are authorized until you approve this revision."]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".")
    subs = parser.add_subparsers(dest="command", required=True)
    start = subs.add_parser("start")
    start.add_argument("--intention", required=True)
    start.add_argument("--spec", required=True)
    for name in ("draft", "review", "approve", "plan", "begin", "finish", "resolve", "status"):
        p = subs.add_parser(name)
        p.add_argument("session")
        if name == "draft":
            p.add_argument("--file", required=True)
        if name == "approve":
            p.add_argument("--hash", required=True)
        if name in {"begin", "finish", "resolve"}:
            p.add_argument("--operation", required=True)
        if name in {"approve", "finish", "resolve"}:
            p.add_argument("--evidence", required=True)
        if name in {"finish", "resolve"}:
            p.add_argument("--url", default="")
        if name == "resolve":
            p.add_argument("--outcome", choices=["applied", "not-applied"], required=True)
    args = parser.parse_args()
    journal = Journal(args.root)
    try:
        if args.command == "start":
            result = journal.start(args.intention, args.spec)
        elif args.command == "draft":
            result = journal.draft(args.session, json.loads(Path(args.file).read_text()))
        elif args.command == "review":
            print(render(journal.status(args.session)))
            return
        elif args.command == "approve":
            result = journal.approve(args.session, args.hash, args.evidence)
        elif args.command in {"finish", "resolve"}:
            result = journal.resolve(args.session, args.operation, "applied" if args.command == "finish" else args.outcome, args.url, args.evidence)
        else:
            method = getattr(journal, args.command)
            result = method(args.session, args.operation) if args.command == "begin" else method(args.session)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ValueError, KeyError, OSError) as error:
        parser.exit(2, f"Error: {error}\n")


if __name__ == "__main__":
    main()
