# API Intake v1

```
POST {RUNSEGUE_INTAKE_API_BASE}/v1/intake
Content-Type: application/json
X-Client-Id: {product}/{version}
X-App-Token: {optional}
```

## Body

| kind | Required |
|------|----------|
| `feedback` | `message` |
| `subscribe` | `email`, `consent: true` |
| `feedback_and_subscribe` | `email`, `message`, `consent: true` |

Common: `product`, `source` (`runsegue`), `context`, `locale`.

## Response

- `201` `{"ok": true}`
- `200` `{"ok": true, "dup": true}`
