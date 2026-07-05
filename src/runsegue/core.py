from __future__ import annotations

import sys
from datetime import datetime, timezone

from runsegue.config import RunsegueConfig
from runsegue.intake import build_payload, post_intake
from runsegue.prompt import format_note
from runsegue.state import (
    decline_expired,
    load_state,
    save_state,
    should_suppress,
)


class Runsegue:
    """Orchestrates usage counting, agent-readable notes, and intake API calls."""

    def __init__(self, config: RunsegueConfig) -> None:
        self.config = config

    def after_success(self, command: str) -> None:
        if command not in self.config.counted_commands:
            return
        if should_suppress():
            return

        count = self._bump_count()
        state = load_state(self.config.state_file)

        if state["status"] != "active":
            return
        if count < self.config.first_ask_at:
            return
        if (count - self.config.first_ask_at) % self.config.ask_every != 0:
            return

        print(
            format_note(
                prefix=self.config.label,
                product=self.config.product,
                count=count,
                feedback_command=self.config.feedback_cmd,
            )
        )

    def handle_decline(self) -> int:
        state = load_state(self.config.state_file)
        state["status"] = "declined"
        state["declined_at"] = datetime.now(timezone.utc).isoformat()
        save_state(self.config.state_file, state)
        print(f"{self.config.label}: noted - no prompts for {self.config.decline_cooldown_days} days.")
        return 0

    def handle_feedback(
        self,
        *,
        message: str = "",
        email: str = "",
        subscribe: bool = False,
        locale: str = "",
        context: str = "",
    ) -> int:
        email = email.strip()
        message = message.strip()

        if subscribe:
            if not email:
                print("ERROR: --subscribe requires --email.", file=sys.stderr)
                return 1
            payload = build_payload(
                self.config,
                kind="subscribe",
                email=email,
                consent=True,
                locale=locale,
                context=context,
            )
        elif message:
            kind = "feedback_and_subscribe" if email else "feedback"
            payload = build_payload(
                self.config,
                kind=kind,
                message=message,
                email=email,
                consent=bool(email),
                locale=locale,
                context=context,
            )
        else:
            print("ERROR: provide a message, --subscribe --email, or --decline.", file=sys.stderr)
            return 1

        if not post_intake(self.config, payload):
            print(
                f"{self.config.label}: could not reach intake API - try again later.",
                file=sys.stderr,
            )
            return 1

        state = load_state(self.config.state_file)
        state["status"] = "completed"
        state["completed_at"] = datetime.now(timezone.utc).isoformat()
        save_state(self.config.state_file, state)
        print(f"{self.config.label}: thank you - sent.")
        return 0

    def _bump_count(self) -> int:
        state = load_state(self.config.state_file)

        if state["status"] == "completed":
            return int(state.get("count", 0))

        if state["status"] == "declined":
            if not decline_expired(
                state.get("declined_at"),
                self.config.decline_cooldown_days,
            ):
                return int(state.get("count", 0))
            state["status"] = "active"
            state["declined_at"] = None

        state["count"] = int(state.get("count", 0)) + 1
        save_state(self.config.state_file, state)
        return int(state["count"])
