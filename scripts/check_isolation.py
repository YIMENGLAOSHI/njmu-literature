#!/usr/bin/env python3
"""仓库隔离与溯源覆盖检查（只读）。"""

from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COVERED_DIRS = ("roster", "metadata", "papers")
IGNORED = {".gitkeep", ".DS_Store"}


def git(*args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=False
    ).stdout


def main() -> int:
    errors: list[str] = []

    if (ROOT / ".gitmodules").exists():
        errors.append(".gitmodules 存在：本仓禁止 submodule")

    remotes = [r for r in git("remote").split() if r]
    extra = [r for r in remotes if r != "origin"]
    if extra:
        errors.append(f"remote 除 origin 外还有：{', '.join(extra)}")

    provenance = ROOT / "PROVENANCE.csv"
    if not provenance.exists():
        errors.append("缺少 PROVENANCE.csv")
        rows = []
    else:
        with provenance.open(encoding="utf-8", newline="") as fh:
            rows = [r for r in csv.DictReader(fh) if r.get("path")]
        missing_cols = {"path", "source_url", "license", "access", "redaction"} - set(rows[0]) if rows else set()
        if missing_cols:
            errors.append(f"PROVENANCE.csv 缺列：{', '.join(sorted(missing_cols))}")

    tracked = {r["path"] for r in rows}
    untracked = []
    for name in COVERED_DIRS:
        base = ROOT / name
        if not base.exists():
            continue
        for path in base.rglob("*"):
            if path.is_file() and path.name not in IGNORED:
                rel = path.relative_to(ROOT).as_posix()
                if rel not in tracked:
                    untracked.append(rel)
    if untracked:
        errors.append(f"{len(untracked)} 个文件未登记 PROVENANCE.csv：" + ", ".join(sorted(untracked)[:5]))

    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print(f"PASS: 无 submodule；remote={remotes or ['origin']}；PROVENANCE 覆盖 {len(tracked)} 个文件")
    return 0


if __name__ == "__main__":
    sys.exit(main())
