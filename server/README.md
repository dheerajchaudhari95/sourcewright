# Sourcewright Advisory - Backend Server (Placeholder)

No backend server is implemented yet. This directory is reserved for the future `/api/v1` service that will replace the `mock` storage mode in `web/assets/js/core/api.js`.

---

## Planned API Surface

Full request/response schemas and validation rules are documented in `docs/api-contract.md`:

- `POST /api/v1/leads` - Create scoping call lead, record consent timestamp/version/IP, return `{ reference, confirmationToken }`
- `GET /api/v1/confirmations/{reference}?token=` - Return `{ firstName, email, reference }` for confirmation view
- `POST /api/v1/newsletter` - Subscribe email to *The Sourcing Note* (`202 Accepted`)
- `PUT /api/v1/intake/{draftId}` - Persist partial 6-step diagnostic intake draft
- `POST /api/v1/intake/{draftId}/submit` - Finalize diagnostic intake submission

---

## Planned Environment Variables

| Variable | Purpose |
| :--- | :--- |
| `PORT` | HTTP port for the API server (e.g. `3000`) |
| `CORS_ORIGIN` | Allowed frontend origin (e.g. `https://www.sourcewright.in`) |
| `DATABASE_URL` | Connection string for persistent leads, consent logs, and intake drafts |
| `TOKEN_SECRET` | HMAC/signing secret for short-lived `confirmationToken` generation |
| `SMTP_HOST` | Outbound mail server host for lead alerts and client confirmations |
| `SMTP_PORT` | Outbound mail server port |
| `SMTP_USER` | Outbound mail server username |
| `SMTP_PASS` | Outbound mail server password |
| `NOTIFY_EMAIL` | Internal advisory inbox (`hello@sourcewright.in`) |
