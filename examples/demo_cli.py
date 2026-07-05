#!/usr/bin/env python3
"""Demo CLI — soglia 3 per vedere Runsegue in azione."""

from __future__ import annotations

import argparse
from pathlib import Path

from runsegue import Runsegue, RunsegueConfig
from runsegue.cli import add_feedback_subparser, run_feedback_command

ROOT = Path(__file__).resolve().parent
STATE = ROOT / ".demo_state.json"

rs = Runsegue(
    RunsegueConfig(
        product="demo-cli",
        client_id="demo-cli/0.1.0",
        state_file=STATE,
        intake_api_base="https://intake.example.com",
        counted_commands=frozenset({"run"}),
        first_ask_at=3,
        ask_every=1,
        feedback_command="python examples/demo_cli.py feedback",
    )
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Runsegue demo")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("run")
    add_feedback_subparser(sub)
    args = parser.parse_args()

    if args.command == "feedback":
        return run_feedback_command(args, rs)

    print("OK: run completed")
    rs.after_success("run")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
