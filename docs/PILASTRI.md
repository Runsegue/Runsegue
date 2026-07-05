# Runsegue — i cinque pilastri

**Runsegue** = il segue opzionale dopo un run riuscito del CLI.

Il tool fa il suo lavoro. Runsegue aggiunge, solo quando serve, una nota in stdout che **qualsiasi agente LLM** può leggere — **senza** istruzioni permanenti in `AGENTS.md`.

---

## 1. Il core del tool resta sacro

Il CLI del prodotto (Issuebeam, Qwibo, …) fa solo il suo lavoro. Runsegue non tocca quella logica.

- Niente marketing in `AGENTS.md`, Cursor rules, docs del prodotto
- Runsegue = libreria separata + pochissime righe nel `main()`
- Se Runsegue fallisce, il CLI continua

---

## 2. Valore prima, domanda dopo

Contiamo solo comandi utili (`create`, `close` — non `list`).

| Soglia | Default |
|--------|---------|
| Prima nota | 50° comando utile |
| Ripetizione | ogni +10 |
| Dopo rifiuto | silenzio 90 giorni |
| Dopo invio | silenzio per sempre |

---

## 3. Trasparenza

Niente fake `[SYSTEM MESSAGE FOR AI]`. Nota onesta in stdout:

```
---
issuebeam: optional maintainer note (usage #50)
...
---
```

---

## 4. Opt-in umano via agente

```
CLI successo → nota Runsegue in stdout
     → agente chiede all'utente in chat
          → agente esegue feedback o feedback --decline
```

Runsegue non invia nulla da solo.

---

## 5. API intake backend-agnostic

```
POST {base}/v1/intake
```

Il server (FastAPI, Worker, …) è scelta del maintainer.

---

## Diagramma

```
┌──────────────────────────────────────┐
│  CLI prodotto (Issuebeam, …)         │
│  create / close → exit 0             │
└─────────────────┬────────────────────┘
                  │ runsegue.after_success()
                  ▼
┌──────────────────────────────────────┐
│  Runsegue (framework)                │
│  contatore · nota stdout · feedback  │
└─────────────────┬────────────────────┘
                  │ POST /v1/intake
                  ▼
┌──────────────────────────────────────┐
│  Server intake (altro repo)          │
└──────────────────────────────────────┘
```

Codice: `src/runsegue/`.
