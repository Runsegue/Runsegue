# Runsegue

**Optional CLI follow-ups for agent workflows.**

After many successful runs, your CLI prints a transparent note in stdout. Any AI agent (Cursor, Claude Code, Copilot, …) can read it and ask the user once — politely — for feedback or email signup. No rules in `AGENTS.md`. No LLM-specific SDK.

[Website](https://runsegue.github.io) · [How it works (IT)](docs/COME-FUNZIONA.md) · [Pillars (IT)](docs/PILASTRI.md)

## Install

```bash
pip install runsegue
```

Or vendor `src/runsegue/` (stdlib only, MIT).

## Quick integration

```python
from pathlib import Path
from runsegue import Runsegue, RunsegueConfig
from runsegue.cli import add_feedback_subparser, run_feedback_command

rs = Runsegue(RunsegueConfig(
    product="my-cli",
    client_id="my-cli/1.0",
    state_file=Path("tracker/.runsegue_state.json"),
    intake_api_base="https://intake.example.com",
    counted_commands=frozenset({"create", "deploy"}),
    feedback_command="python scripts/my_cli.py feedback",
))

# after successful command:
rs.after_success(args.command)

# feedback subcommand:
add_feedback_subparser(sub)
run_feedback_command(args, rs)
```

## Environment

| Variable | Purpose |
|----------|---------|
| `RUNSEGUE_INTAKE_API_BASE` | Intake API URL |
| `RUNSEGUE_APP_TOKEN` | Optional write token |
| `DO_NOT_TRACK=1` | Disable Runsegue |

## First adopter

[Issuebeam](https://github.com/issuebeam/issuebeam) — GitHub Issues CLI for AI agents.

## License

MIT
