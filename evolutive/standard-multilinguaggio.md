# Evolutiva — Runsegue come standard multilinguaggio

> Stato: **da decidere**. Nessuna implementazione. File di tracciamento per riprendere il ragionamento.

## Il problema aperto

Domanda dell'utente:

> "Come possono gli sviluppatori implementarlo in qualsiasi strumento che creano, adatto alle LLM? Se questo passaggio logico non regge, il progetto non serve a niente."

## Il passaggio logico (regge)

Runsegue **non si integra con nessun LLM**. Scrive una nota in **stdout**.

Gli agenti (Cursor, Claude Code, Copilot CLI, Gemini CLI, Aider, …) **leggono già l'output** dei comandi shell che eseguono. Quindi una nota chiara in stdout è leggibile da **qualsiasi** agente — senza SDK, senza API OpenAI/Anthropic, senza plugin.

Questo meccanismo è già implementato: `prompt.py` scrive il blocco, `state.py` decide quando.

## I 3 buchi che rendono il passaggio incompleto

### Buco 1 — Oggi funziona solo per CLI Python

`core.py`, `cli.py`, `demo_cli.py` sono Python. Uno sviluppatore che scrive un tool in **Node, Go, Rust** non può adottarlo.

Il pattern è però **solo testo in stdout + una POST HTTP**: nessun motivo tecnico per restare Python-only. Il limite è artificiale.

### Buco 2 — Manca la spec del FORMATO della nota

Il vero prodotto riusabile **non è la libreria Python**: è **il formato della nota stdout** come piccolo standard.

```
--- (delimitatore riconoscibile dall'agente)
<prodotto>: nota per l'agente (usage #N)
<istruzioni: cosa l'agente può proporre>
<comandi feedback / subscribe / decline>
---
```

Se lo standard è documentato, chiunque lo implementa in ~20 righe in qualsiasi linguaggio. Oggi il formato esiste **nascosto dentro `prompt.py`**, non è dichiarato come standard.

### Buco 3 — Nessuna prova che un agente lo capisca

Mai messa la nota davanti a un agente reale (Cursor/Claude) per verificare che la **interpreti** e proponga il feedback come previsto. È teoria, non testata.

## Riposizionamento proposto (da validare)

Runsegue = **standard per la nota stdout** + **adapter minimi per linguaggio**, non "pacchetto Python".

- Livello 1: **spec del formato** (linguaggio-agnostica) — il cuore
- Livello 2: **adapter** Python (esiste), poi Node / Go / … (contatore, soglia, stato, POST)
- Livello 3 (opzionale, altro repo): **server intake** `POST /v1/intake`

Stima onesta: oggi Runsegue è al ~30% dell'idea. C'è il meccanismo, manca il posizionamento come **protocollo/standard**.

## Decisioni ancora aperte (da chiedere all'utente)

1. Runsegue è uno **standard + adapter multilinguaggio**, una **libreria Python** e basta, o un **servizio completo** (standard + adapter + server gestito)?
2. Prima prova richiesta: **test con agente reale**, **demo Python end-to-end**, o **solo concept a parole**?
3. Sito `runsegue.github.io`: comunica **come implementarlo**, **perché esiste**, o non conta per ora?

## Vincoli dell'utente (non violare)

- Progetti **separati e atomici**. NON unire Issuebeam + qwibo-leads + Runsegue.
- Integrazione Issuebeam e server intake = **evolutive future**, solo dove l'utente decide.
- Non implementare nulla senza conferma.

## Prossimo passo

Riprendere da qui: rispondere alle 3 decisioni aperte, poi decidere se il codice attuale è base valida o va rifatto come standard-first.
