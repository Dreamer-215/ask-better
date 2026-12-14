"""Small, local store for ask-better. No network, transcript, or activity log."""
import argparse
import json
import os
import re
import secrets
import sys
import tempfile
from contextlib import contextmanager
from datetime import date
from pathlib import Path

FILE = Path.home() / ".ask-better" / "profile.json"
MODES = ("manual", "auto", "off")
KINDS = ("preference", "progress", "reminder")
SOURCES = ("stated", "confirmed", "requested")


def check_note(note):
    if not isinstance(note, dict) or set(note) != {"kind", "topic", "text", "source"}:
        raise ValueError("Expected kind, topic, text and source")
    if note["kind"] not in KINDS or note["source"] not in SOURCES:
        raise ValueError("Invalid kind or source")
    if note["kind"] == "reminder" and note["source"] == "stated":
        raise ValueError("Reminders require an explicit request or confirmation")
    for key, size in (("topic", 48), ("text", 160)):
        value = note[key]
        if not isinstance(value, str) or not 0 < len(value.strip()) <= size or not value.isprintable():
            raise ValueError(f"{key} must be a single line of 1 to {size} characters")
        note[key] = value.strip()


def load():
    if not FILE.exists():
        return {"version": 1, "mode": "off", "entries": []}
    data = json.loads(FILE.read_text(encoding="utf-8-sig"))
    if (not isinstance(data, dict) or data.get("version") != 1
            or data.get("mode") not in MODES or not isinstance(data.get("entries"), list)):
        raise ValueError("Invalid profile format. Original file preserved")
    ids, keys = set(), set()
    for item in data["entries"]:
        if not isinstance(item, dict) or not {"id", "updated"} <= set(item):
            raise ValueError("Missing profile ID or date")
        check_note({k: v for k, v in item.items() if k not in ("id", "updated")})
        key = (item["kind"], item["topic"])
        if (not isinstance(item["id"], str) or not re.fullmatch("[0-9a-f]{12}", item["id"])
                or item["id"] in ids or key in keys):
            raise ValueError("Invalid or duplicate profile ID or topic")
        ids.add(item["id"])
        keys.add(key)
    return data


@contextmanager
def writer():
    FILE.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    # Serialize concurrent edits from different chats. Closing releases the lock.
    with (FILE.parent / "profile.lock").open("a+b") as handle:
        handle.seek(0)
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        yield


def write(data):
    tmp = tempfile.NamedTemporaryFile(
        dir=FILE.parent, prefix=".profile-", mode="w", encoding="utf-8", delete=False
    )
    try:
        with tmp:
            json.dump(data, tmp, ensure_ascii=False, indent=2)
            tmp.write("\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp.name, FILE)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def save_note(data, note):
    check_note(note)
    if data["mode"] == "off":
        raise ValueError("Profile disabled. Nothing saved")
    if data["mode"] == "manual" and note["source"] != "requested":
        raise ValueError("Manual mode requires an explicit save request")
    entries = data["entries"]
    old = next((x for x in entries if (x["kind"], x["topic"]) ==
                (note["kind"], note["topic"])), None)
    if old and old["text"] == note["text"]:
        return {"action": "unchanged", "id": old["id"]}
    action = "updated" if old else "added"
    if old is None:
        old = {"id": secrets.token_hex(6)}
        entries.append(old)
    old.update(note, updated=date.today().isoformat())
    return {"action": action, "id": old["id"]}


def run(args):
    op = args.operation
    if op in ("recall", "show"):
        data = load()
        if data["mode"] == "off" and op == "recall":
            return {"mode": "off", "entries": []}
        return data
    note = json.loads(sys.stdin.buffer.read().decode("utf-8-sig")) if op == "put" else None
    with writer():
        data = load()
        if op == "put":
            result = save_note(data, note)
            if result["action"] == "unchanged":
                return result
        elif op == "mode":
            data["mode"] = args.value
            result = {"mode": args.value}
        elif op == "forget":
            found = next((x for x in data["entries"] if x["id"] == args.id), None)
            if not found:
                raise ValueError("No entry with that ID")
            data["entries"].remove(found)
            result = {"removed": args.id}
        else:
            data["entries"].clear()
            result = {"cleared": True, "mode": data["mode"]}
        write(data)
        return result


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="operation", required=True)
    for action in ("recall", "show", "put", "clear"):
        commands.add_parser(action)
    commands.add_parser("mode").add_argument("value", choices=MODES)
    commands.add_parser("forget").add_argument("id")
    try:
        print(json.dumps(run(parser.parse_args()), ensure_ascii=False))
    except (OSError, ValueError, TypeError) as exc:
        sys.exit(f"Profile operation failed. {exc}")


if __name__ == "__main__":
    main()
