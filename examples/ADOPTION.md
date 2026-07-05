# Adopting Runsegue

```python
from pathlib import Path
from runsegue import Runsegue, RunsegueConfig
from runsegue.cli import add_feedback_subparser, run_feedback_command

rs = Runsegue(RunsegueConfig(
    product="issuebeam",
    client_id="issuebeam-cli/1.0",
    state_file=Path("tracker/.runsegue_state.json"),
    intake_api_base="https://intake.example.com",
    counted_commands=frozenset({"create", "comment", "close", "close-batch"}),
    feedback_command="python scripts/github_issue.py feedback",
    context_provider=repo_slug,
))
```

Issuebeam is consumer #1, not the framework.
