"""Cross-platform test runner.

This wraps pytest so you don't have to remember the custom CLI flags.

Examples:
  python run_tests.py
  python run_tests.py --browser firefox
  python run_tests.py --headed --slowmo 250
  python run_tests.py --test tests/test_insider_flow.py::test_insider_careers_flow
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from typing import List


def build_pytest_args(ns: argparse.Namespace) -> List[str]:
    args: List[str] = ["-q"]

    # Map wrapper arguments to our conftest options
    args.append(f"--run-browser={ns.browser}")
    if ns.headed:
        args.append("--run-headed")
    if ns.slowmo and ns.slowmo > 0:
        args.append(f"--run-slowmo={ns.slowmo}")

    if ns.test:
        args.append(ns.test)
    return args


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Playwright + pytest suite")
    parser.add_argument(
        "--browser",
        default="chromium",
        choices=["chromium", "firefox"],
        help="Browser to run tests with",
    )
    parser.add_argument(
        "--headed",
        action="store_true",
        default=False,
        help="Run in headed (non-headless) mode",
    )
    parser.add_argument(
        "--slowmo",
        type=int,
        default=0,
        help="Slow down Playwright operations (ms); use for debugging",
    )
    parser.add_argument(
        "--test",
        default=None,
        help="Optional pytest node id (e.g. tests/test_insider_flow.py::test_insider_careers_flow)",
    )
    ns = parser.parse_args()

    cmd = [sys.executable, "-m", "pytest", *build_pytest_args(ns)]
    print("Running:", " ".join(cmd))
    completed = subprocess.run(cmd)
    return int(completed.returncode)


if __name__ == "__main__":
    raise SystemExit(main())
