# Runsegue — come funziona

## Moduli

| File | Ruolo |
|------|--------|
| `config.py` | Config prodotto |
| `state.py` | JSON locale + CI / DO_NOT_TRACK |
| `prompt.py` | Testo nota stdout |
| `intake.py` | POST `/v1/intake` |
| `core.py` | Classe `Runsegue` |
| `cli.py` | Helper subcommand `feedback` |

## Integrazione (3 passi)

```python
from runsegue import Runsegue, RunsegueConfig

rs = Runsegue(RunsegueConfig(...))

# 1. Dopo successo
rs.after_success(args.command)

# 2. Subcommand feedback (argparse)
from runsegue.cli import add_feedback_subparser, run_feedback_command
```

## Perché funziona con qualsiasi LLM

L'agente **legge già stdout** quando esegue comandi shell. Runsegue non integra Cursor/Claude/OpenAI: scrive nel posto che tutti leggono.

## Stato locale

File: `tracker/.runsegue_state.json` (gitignored)

## Env

| Variabile | Effetto |
|-----------|---------|
| `RUNSEGUE_INTAKE_API_BASE` | URL API |
| `RUNSEGUE_APP_TOKEN` | Token opzionale |
| `DO_NOT_TRACK=1` | Off |

## Demo

```bash
pip install -e .
python examples/demo_cli.py run
```

Soglia demo: 3 run.

## Prossimi passi

- [ ] Hook in Issuebeam `github_issue.py`
- [ ] `POST /v1/intake` su server intake (es. qwibo-leads)
