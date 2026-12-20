#!/usr/bin/env python3
# ************************************************************************
# STARISIAN TECHNOLOGIES - PROPRIETARY AND CONFIDENTIAL
# Copyright © 2026 Starisian Technologies (Max Barrett)
# PATENT PENDING — Inventors: Max Barrett (@MaximillianGroup), Obafa (@Obafa, select applications)
# Jurisdiction: Los Angeles, CA
# ************************************************************************
"""License-header gate (CI job ``license-headers``).

All Starisian Technologies code is proprietary. LICENSE.md is the only
license, and LICENSE_HEADER.md defines the headers. This check fails when:

1. a source file does not open with a proprietary header, that is, within
   its first HEADER_WINDOW lines it lacks either of the two marker lines
   that every header in LICENSE_HEADER.md contains; or
2. any tracked file carries a marker of another license (an SPDX
   identifier, BSL 1.1 fields, or the retired "Copyright (c)" form).

LICENSE.md and LICENSE_HEADER.md may name these markers; nothing else may.

Usage: python3 .github/scripts/check-license-headers.py
Standard library only, so it runs on a bare runner.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

# Both marker lines appear in every header variant in LICENSE_HEADER.md.
COPYRIGHT_MARKER = re.compile(
    r"Copyright © \d{4}(?:[–-]\d{4})? Starisian Technologies \(Max Barrett\)"
)
NOTICE_MARKER = re.compile(r"STARISIAN TECHNOLOGIES(?: -)? PROPRIETARY AND CONFIDENTIAL")

# A header must sit at the top of the file. The Full header is 17 lines; the
# window allows a shebang, `<?php`, or an encoding line before it.
HEADER_WINDOW = 25

SOURCE_SUFFIXES = {
    ".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx",
    ".php", ".py", ".sh", ".html",
}

# Files that may be empty or hold only package declarations.
HEADER_EXEMPT_NAMES = {"__init__.py"}

# Third-party, vendored and generated trees keep their upstream notices.
EXEMPT_PREFIXES = ("vendor/", "node_modules/", "dist/", "build/")

# Assembled from parts so this file does not match its own scan.
FOREIGN_MARKERS = [
    "SPDX" + "-License-Identifier",
    "Business" + " Source License",
    "Change" + " License:",
    "Copyright" + " (c) Starisian Technologies",
]

# The license texts themselves may name other licenses' markers.
FOREIGN_SCAN_EXEMPT = {"LICENSE.md", "LICENSE_HEADER.md"}


def tracked_files() -> list[str]:
    out = subprocess.run(
        ["git", "ls-files", "-z"], check=True, capture_output=True, text=True
    ).stdout
    return [f for f in out.split("\0") if f]


def main() -> int:
    problems: list[str] = []

    for name in tracked_files():
        if name.startswith(EXEMPT_PREFIXES):
            continue
        path = Path(name)
        try:
            text = path.read_text(encoding="utf-8")
        except (FileNotFoundError, IsADirectoryError, UnicodeDecodeError):
            continue  # deleted in the working tree, a submodule, or binary

        if name not in FOREIGN_SCAN_EXEMPT:
            for marker in FOREIGN_MARKERS:
                if marker in text:
                    problems.append(
                        f'{name}: carries a non-proprietary license marker ("{marker}")'
                    )

        if path.suffix not in SOURCE_SUFFIXES or path.name in HEADER_EXEMPT_NAMES:
            continue

        head = "\n".join(text.splitlines()[:HEADER_WINDOW])
        if not (COPYRIGHT_MARKER.search(head) and NOTICE_MARKER.search(head)):
            problems.append(
                f"{name}: does not open with a proprietary header from LICENSE_HEADER.md"
            )

    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        print(
            f"\n{len(problems)} license problem(s). All Starisian Technologies code is "
            "proprietary: see LICENSE.md and LICENSE_HEADER.md.",
            file=sys.stderr,
        )
        return 1

    print("license headers: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
