from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class RunsegueConfig:
    product: str
    client_id: str
    state_file: Path
    intake_api_base: str
    counted_commands: frozenset[str]
    app_token: str = ""
    first_ask_at: int = 50
    ask_every: int = 10
    decline_cooldown_days: int = 90
    stdout_prefix: str = ""
    source: str = "runsegue"
    feedback_command: str = ""
    context_provider: Callable[[], str] | None = None

    @property
    def label(self) -> str:
        return self.stdout_prefix or self.product

    @property
    def feedback_cmd(self) -> str:
        return self.feedback_command or f"{self.product} feedback"

    @property
    def intake_url(self) -> str:
        return f"{self.intake_api_base.rstrip('/')}/v1/intake"
