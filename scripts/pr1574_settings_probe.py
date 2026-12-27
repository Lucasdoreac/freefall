#!/usr/bin/env python3
"""Compare the Siri Settings blocking path on origin/main and this worktree."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SETTINGS = "app/Sources/FreefallApp/SettingsView.swift"
SPEECH = "app/Sources/FreefallClient/Speech.swift"
BASE = "origin/main"

def from_git(ref: str, path: str) -> str:
    result = subprocess.run(["git", "show", f"{ref}:{path}"], cwd=ROOT,
                            text=True, capture_output=True, check=False)
    if result.returncode:
        raise RuntimeError(f"cannot read {ref}:{path}: {result.stderr.strip()}")
    return result.stdout

def check(settings: str, speech: str) -> tuple[bool, list[str]]:
    problems = []
    if "ForEach(SystemSpeech.voices" in settings:
        problems.append("picker reads the lazy Siri catalog during SwiftUI rendering")
    if "Task.detached { SystemSpeech().availableVoices() }" not in settings:
        problems.append("catalog discovery is not moved off the Settings task")
    if "ForEach(systemVoices" not in settings:
        problems.append("picker is not backed by the asynchronously loaded catalog")
    if "finished.wait(timeout: .now() + 2)" not in speech:
        problems.append("osascript catalog wait has no 2-second bound")
    return not problems, problems

def main() -> int:
    try:
        before = check(from_git(BASE, SETTINGS), from_git(BASE, SPEECH))
        after = check((ROOT / SETTINGS).read_text(), (ROOT / SPEECH).read_text())
    except (OSError, RuntimeError) as error:
        print(f"ERROR: {error}")
        return 2
    print("before origin/main: " + ("PASS" if before[0] else "FAIL: " + "; ".join(before[1])))
    print("after worktree:     " + ("PASS" if after[0] else "FAIL: " + "; ".join(after[1])))
    if before[0] or not after[0]:
        print("comparison: INCONCLUSIVE (expected baseline FAIL and candidate PASS)")
        return 1
    print("comparison: PASS (Settings blocking path removed; process wait bounded)")
    print("scope: source-level guard only; GUI latency and Siri audio are not measured")
    return 0

if __name__ == "__main__":
    sys.exit(main())
