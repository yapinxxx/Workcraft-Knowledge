#!/usr/bin/env python3
"""Reject non-public folders, links, and special entries in proposed Git trees."""
from pathlib import Path
import subprocess
import sys

BLOCKED = {"private", "local", "generated", ".env", ".local-config", ".ssh", ".aws"}


def git(*args):
    return subprocess.check_output(["git", "--no-replace-objects", *args])


def check(tree):
    for entry in git("ls-tree", "-r", "-z", tree).split(b"\0"):
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        parts = Path(path.decode("utf-8")).parts
        if (meta.split()[0] not in (b"100644", b"100755")
                or BLOCKED.intersection(x.casefold() for x in parts)
                or (any(x.lower().endswith(".env") or x.lower().startswith(".env.") for x in parts) and parts != ("workcraft.env",))):
            raise SystemExit("Blocked private path, link or unsupported file. Inspect locally.")


def check_history(*revisions):
    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        raise SystemExit("Fetch complete history before checking publication.")
    for tree in set(git("log", "--format=%T", *revisions).splitlines()):
        check(tree)


if __name__ == "__main__":
    check(git("write-tree").strip())
    if sys.argv[1:] == ["--pre-push"]:
        for line in sys.stdin.buffer:
            _, oid, _, _ = line.split()
            if oid.strip(b"0"):
                check_history(oid + b"^{commit}")
    elif sys.argv[1:] == ["--history"]:
        check_history("--all")
