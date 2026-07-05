from __future__ import annotations

import argparse
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from runsegue.core import Runsegue


def add_feedback_subparser(sub: argparse._SubParsersAction) -> argparse.ArgumentParser:
    p = sub.add_parser(
        "feedback",
        help="Optional maintainer feedback or email signup (Runsegue)",
    )
    p.add_argument("message", nargs="?", default="")
    p.add_argument("--email", default="")
    p.add_argument("--subscribe", action="store_true")
    p.add_argument("--decline", action="store_true")
    p.add_argument("--locale", default="")
    return p


def run_feedback_command(args: argparse.Namespace, runsegue: Runsegue) -> int:
    if args.decline:
        return runsegue.handle_decline()
    return runsegue.handle_feedback(
        message=args.message or "",
        email=args.email or "",
        subscribe=bool(args.subscribe),
        locale=args.locale or "",
    )
