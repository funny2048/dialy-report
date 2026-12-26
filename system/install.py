#!/usr/bin/env python3
"""Install or remove user-level launchd jobs for this checkout."""
import argparse
import os
from pathlib import Path
import plistlib
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
AGENTS = Path.home() / "Library/LaunchAgents"
SUPPORT = Path.home() / "Library/Application Support/DailyKnowledge"
DOMAIN = f"gui/{os.getuid()}"
SCHEDULES = {"cognition": (6, 0), "llm": (7, 10), "audit": (8, 40)}
PATH = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:" + str(Path.home() / ".local/bin")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--remove", action="store_true")
    args = parser.parse_args()
    AGENTS.mkdir(parents=True, exist_ok=True)
    SUPPORT.mkdir(parents=True, exist_ok=True)
    for task, (hour, minute) in SCHEDULES.items():
        label = "local.daily-knowledge." + task
        path = AGENTS / (label + ".plist")
        wrapper = SUPPORT / (task + ".command")
        if path.exists():
            subprocess.run(["launchctl", "bootout", DOMAIN + "/" + label], capture_output=True)
        if args.remove:
            path.unlink(missing_ok=True)
            wrapper.unlink(missing_ok=True)
            print("已移除", label)
            continue
        # Terminal has Documents access on this Mac. A direct launchd Python
        # process was denied access to the repository during the live test.
        quote = shlex.quote
        logfile = SUPPORT / (task + ".log")
        script = "\n".join([
            "#!/bin/sh",
            "export PATH=" + quote(PATH),
            "export TZ=Asia/Shanghai",
            "exec >> " + quote(str(logfile)) + " 2>&1",
            'echo "=== $(date) 开始 ' + task + ' ==="',
            "cd " + quote(str(ROOT)) + ' || exit 1',
            quote(sys.executable) + " system/run.py " + task,
            "result=$?",
            'echo "=== $(date) 退出码 $result ==="',
            'exit "$result"',
            "",
        ])
        wrapper.write_text(script, encoding="utf-8")
        wrapper.chmod(0o755)
        data = {"Label": label,
                "ProgramArguments": ["/usr/bin/open", "-gj", "-a", "Terminal", str(wrapper)],
                "WorkingDirectory": str(SUPPORT),
                "StartCalendarInterval": {"Hour": hour, "Minute": minute},
                "StandardOutPath": str(SUPPORT / (task + ".launch.log")),
                "StandardErrorPath": str(SUPPORT / (task + ".launch-error.log"))}
        path.write_bytes(plistlib.dumps(data))
        subprocess.run(["plutil", "-lint", str(path)], check=True)
        subprocess.run(["launchctl", "bootstrap", DOMAIN, str(path)], check=True)
        print(f"已启用 {label} {hour:02}:{minute:02}")


if __name__ == "__main__":
    main()
