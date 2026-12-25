#!/usr/bin/env python3
"""PreToolUse hook that forces confirmation before creating or publishing a GitHub PR."""

import json
import os
import re
import shlex
import sys

SEPARATORS = {";", "&&", "||", "|", "&", "\n"}
ENV_ASSIGN_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=.*")
FALLBACK_RE = re.compile(r"\bgh\s+(?:(?:-R|--repo)(?:=|\s+)\S+\s+)?pr\s+(create|ready)\b")


def matched_pr_action(command_line: str) -> str | None:
    if not command_line:
        return None

    try:
        lexer = shlex.shlex(command_line, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
    except ValueError:
        m = FALLBACK_RE.search(command_line)
        return m.group(1) if m else None

    segments: list[list[str]] = []
    current: list[str] = []
    for tok in tokens:
        if tok in SEPARATORS:
            if current:
                segments.append(current)
                current = []
        else:
            current.append(tok)
    if current:
        segments.append(current)

    for seg in segments:
        i = 0
        while i < len(seg):
            if seg[i] == "env":
                i += 1
                while i < len(seg) and (seg[i].startswith("-") or ENV_ASSIGN_RE.match(seg[i])):
                    i += 1
                continue
            if ENV_ASSIGN_RE.match(seg[i]):
                i += 1
                continue
            break

        if i >= len(seg) or os.path.basename(seg[i]) != "gh":
            continue

        # Scan args after `gh`, skipping top-level flags like `-R owner/repo`
        j = i + 1
        while j < len(seg):
            tok = seg[j]
            if tok in ("-R", "--repo"):
                j += 2
                continue
            if tok.startswith("-"):
                j += 1
                continue
            break

        if j + 1 < len(seg) and seg[j] == "pr" and seg[j + 1] in ("create", "ready"):
            return seg[j + 1]

    return None


def main() -> None:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    args = (payload.get("toolCall") or {}).get("args") or {}
    cmd = args.get("CommandLine") or args.get("commandLine") or ""
    action = matched_pr_action(cmd)

    if action:
        print(
            json.dumps(
                {
                    "decision": "force_ask",
                    "reason": f"Confirm before running `gh pr {action}`.",
                }
            )
        )
    else:
        print("{}")


if __name__ == "__main__":
    main()
