#!/usr/bin/env python3
"""Install Humanizer Omni into every AI tool on this computer.

    python3 install.py              install or upgrade the skill in every agent found
    python3 install.py --all        also create the folders for agents not found yet
    python3 install.py --mcp        also register the MCP server (Claude Desktop, Claude Code, Cursor, Gemini CLI)
    python3 install.py --cli        also add an `hz` command to your PATH
    python3 install.py --list       show where it would go, change nothing
    python3 install.py --uninstall  remove everything this installer added

Standard library only. Safe to run again: it upgrades in place and keeps a backup of
any config file it edits.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

NAME = "humanizer-omni"
SRC = Path(__file__).resolve().parent
PAYLOAD = ["SKILL.md", "VERSION", "LICENSE", "CREDITS.md", "references", "scripts"]
HOME = Path.home()

AGENTS = [
    # (label, folder that shows the agent is installed, skills folder)
    ("Claude Code", HOME / ".claude", HOME / ".claude" / "skills"),
    ("OpenAI Codex", HOME / ".codex", HOME / ".codex" / "skills"),
    ("Gemini CLI", HOME / ".gemini", HOME / ".gemini" / "skills"),
    ("Cursor", HOME / ".cursor", HOME / ".cursor" / "skills"),
    ("GitHub Copilot", HOME / ".copilot", HOME / ".copilot" / "skills"),
    ("OpenCode", HOME / ".config" / "opencode", HOME / ".config" / "opencode" / "skills"),
    ("Agent Skills (shared)", HOME / ".agents", HOME / ".agents" / "skills"),
]


def version_of(folder: Path) -> str:
    v = folder / "VERSION"
    return v.read_text(encoding="utf-8").strip() if v.exists() else "?"


def ours(folder: Path) -> bool:
    """Only ever replace or delete a folder that holds this skill."""
    skill = folder / "SKILL.md"
    return skill.exists() and f"name: {NAME}" in skill.read_text(encoding="utf-8", errors="ignore")[:400]


def copy_payload(dest: Path, dry: bool) -> str:
    if dest.exists():
        if not ours(dest):
            return f"skipped: {dest} exists and is not Humanizer Omni"
        old = version_of(dest)
        if not dry:
            shutil.rmtree(dest)
        action = f"upgraded {old} -> {version_of(SRC)}"
    else:
        action = f"installed {version_of(SRC)}"
    if not dry:
        dest.mkdir(parents=True)
        for item in PAYLOAD:
            s = SRC / item
            if s.is_dir():
                shutil.copytree(s, dest / item, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
            elif s.exists():
                shutil.copy2(s, dest / item)
    return action


def merge_json(path: Path, key_path: list, value: dict, dry: bool, remove: bool = False) -> str:
    data = {}
    if path.exists():
        try:
            data = json.loads(path.read_text(encoding="utf-8") or "{}")
        except json.JSONDecodeError:
            return f"skipped: {path} is not valid JSON"
    node = data
    for k in key_path:
        node = node.setdefault(k, {})
    if remove:
        if NAME not in node:
            return "nothing to remove"
        node.pop(NAME)
    else:
        node[NAME] = value
    if not dry:
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            shutil.copy2(path, path.with_suffix(path.suffix + ".bak"))
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return ("removed from " if remove else "registered in ") + str(path)


def desktop_config() -> Path:
    system = platform.system()
    if system == "Darwin":
        return HOME / "Library" / "Application Support" / "Claude" / "claude_desktop_config.json"
    if system == "Windows":
        return Path(os.environ.get("APPDATA", HOME / "AppData" / "Roaming")) / "Claude" / "claude_desktop_config.json"
    return HOME / ".config" / "Claude" / "claude_desktop_config.json"


def home_install() -> Path:
    return HOME / f".{NAME}"


def main() -> int:
    ap = argparse.ArgumentParser(description="Install Humanizer Omni into your AI tools.")
    ap.add_argument("--all", action="store_true", help="install for every supported agent, even ones not found")
    ap.add_argument("--target", action="append", default=[], help="also install into this skills folder")
    ap.add_argument("--mcp", action="store_true", help="register the MCP server")
    ap.add_argument("--cli", action="store_true", help="add an `hz` command")
    ap.add_argument("--list", action="store_true", help="show the plan and change nothing")
    ap.add_argument("--uninstall", action="store_true")
    a = ap.parse_args()
    dry = a.list
    if not (SRC / "SKILL.md").exists():
        print("Run this from the unzipped humanizer-omni folder.")
        return 1
    print(f"Humanizer Omni {version_of(SRC)} {'(dry run)' if dry else ''}")

    # 1. a stable home copy that MCP servers and the hz command point at
    home = home_install()
    targets = [("Home copy (for MCP and hz)", home)]
    for label, marker, skills in AGENTS:
        if a.all or marker.exists() or (skills / NAME).exists():
            targets.append((label, skills / NAME))
    targets += [(f"Custom ({t})", Path(t).expanduser() / NAME) for t in a.target]

    for label, dest in targets:
        if a.uninstall:
            if dest.exists() and ours(dest):
                if not dry:
                    shutil.rmtree(dest)
                print(f"  {label:<26} removed {dest}")
            continue
        print(f"  {label:<26} {copy_payload(dest, dry)}  ({dest})")

    hz = home / "scripts" / "hz.py"
    py = sys.executable or "python3"
    server = {"command": py, "args": [str(hz), "mcp"]}
    if a.mcp or a.uninstall:
        print("MCP server:")
        for label, path, keys in (("Claude Desktop", desktop_config(), ["mcpServers"]),
                                  ("Cursor", HOME / ".cursor" / "mcp.json", ["mcpServers"]),
                                  ("Gemini CLI", HOME / ".gemini" / "settings.json", ["mcpServers"])):
            if a.uninstall and not path.exists():
                continue
            if not a.uninstall and not (path.exists() or path.parent.exists()):
                continue
            print(f"  {label:<26} {merge_json(path, keys, server, dry, remove=a.uninstall)}")
        if shutil.which("claude"):
            cmd = ["claude", "mcp", "remove", NAME, "-s", "user"] if a.uninstall else ["claude", "mcp", "add", NAME, "-s", "user", "--", py, str(hz), "mcp"]
            if not dry:
                subprocess.run(cmd, capture_output=True, text=True)
            print(f"  {'Claude Code':<26} {'removed' if a.uninstall else 'registered'} with `claude mcp`")

    if a.cli or a.uninstall:
        if platform.system() == "Windows":
            shim = Path(os.environ.get("LOCALAPPDATA", HOME)) / NAME / "hz.cmd"
            body = f'@echo off\r\n"{py}" "{hz}" %*\r\n'
        else:
            shim = HOME / ".local" / "bin" / "hz"
            body = f'#!/bin/sh\nexec "{py}" "{hz}" "$@"\n'
        if a.uninstall:
            if shim.exists() and NAME in shim.read_text(encoding="utf-8", errors="ignore"):
                if not dry:
                    shim.unlink()
                print(f"  hz command                 removed {shim}")
        else:
            if not dry:
                shim.parent.mkdir(parents=True, exist_ok=True)
                shim.write_text(body, encoding="utf-8")
                if platform.system() != "Windows":
                    shim.chmod(0o755)
            on_path = str(shim.parent) in os.environ.get("PATH", "").split(os.pathsep)
            print(f"  hz command                 {shim}" + ("" if on_path else f"  (add {shim.parent} to your PATH)"))

    if not a.uninstall:
        print("\nDone. In any agent, ask: \"humanize this\" or \"audit this draft\".")
        print("For Claude.ai, ChatGPT or Gemini, upload the release ZIP on their Skills page instead.")
        if not (a.mcp or a.cli):
            print("Optional: python3 install.py --mcp --cli")
    return 0


if __name__ == "__main__":
    sys.exit(main())
