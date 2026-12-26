#!/usr/bin/env python3
"""Install or remove user-level launchd jobs for this checkout."""
import argparse
import os
from pathlib import Path
import plistlib
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
AGENTS = Path.home() / "Library/LaunchAgents"
DOMAIN = f"gui/{os.getuid()}"
SCHEDULES = {"cognition": (6, 0), "llm": (7, 10), "audit": (8, 40)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--remove", action="store_true")
    args = parser.parse_args()
    AGENTS.mkdir(parents=True, exist_ok=True)
    (ROOT / ".runtime").mkdir(exist_ok=True)
    for task, (hour, minute) in SCHEDULES.items():
        label = "local.daily-knowledge." + task
        path = AGENTS / (label + ".plist")
        if path.exists():
            subprocess.run(["launchctl", "bootout", DOMAIN + "/" + label], capture_output=True)
        if args.remove:
            if path.exists():
                path.unlink()
            print("已移除", label)
            continue
        data = {"Label": label, "ProgramArguments": [sys.executable, str(ROOT / "system/run.py"), task],
                "WorkingDirectory": str(ROOT), "StartCalendarInterval": {"Hour": hour, "Minute": minute},
                "StandardOutPath": str(ROOT / ".runtime" / (task + ".stdout.log")),
                "StandardErrorPath": str(ROOT / ".runtime" / (task + ".stderr.log")),
                "EnvironmentVariables": {"PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/Users/mac/.local/bin",
                                         "TZ": "Asia/Shanghai"}}
        path.write_bytes(plistlib.dumps(data))
        subprocess.run(["plutil", "-lint", str(path)], check=True)
        subprocess.run(["launchctl", "bootstrap", DOMAIN, str(path)], check=True)
        print(f"已启用 {label} {hour:02}:{minute:02}")


if __name__ == "__main__":
    main()
