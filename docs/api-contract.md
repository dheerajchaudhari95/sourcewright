# Sourcewright Advisory - Backend API Contract (`/api/v1`)

All API endpoints are served on the same origin under `/api/v1/` by Django REST Framework, use JSON (`Content-Type: application/json`), enforce `X-CSRFToken` on state-changing requests (`POST`, `PUT`), and reject payloads over `65536` bytes or malformed JSON cleanly.

## 1. Endpoints

### `POST /api/v1/leads/`
Submits a scoping call request from `/contact/`. Enforces the `website` honeypot (filled returns fake `201` without saving), `formStartedAt` signed timestamp (`>= 3s`), `leads` rate limit (`5/hour`), and optional Cloudflare Turnstile verification.

**Request Body:**
```json
{
  "fullName": "Rohit Malhotra",
  "role": "Owner or Managing Director",
  "company": "Malhotra Home Furnishings",
  "cityState": "Panipat, Haryana",
  "phone": "+91 98100 00000",
  "email": "rohit@malhotrafurnishings.in",
  "decisionFacing": "Evaluating whether to partner on outer-region delivery.",
  "consent": true,
  "consentTextVersion": "2026-10-01",
  "website": "",
  "formStartedAt": "<signed-timestamp>"
}
```

**Validation Rules:**
- `fullName`: required, stripped of HTML (max 120 chars). Error: `"This field is required"`.
- `company`: required, stripped of HTML (max 160 chars). Error: `"This field is required"`.
- `phone`: required, Indian 10-digit formats with optional `+91` / leading `0` (spaces and dashes tolerated). Error: `"This field is required"` or `"Enter a valid 10-digit Indian phone number"`.
- `email`: required, valid email format (max 254 chars). Error: `"This field is required"` or `"Enter a valid email address"`.
- `role`, `cityState` (max 120 chars), `message` (max 4,000 chars), `decisionFacing` (optional string appended to `Lead.message` as `"Decision they are facing: ..."`): optional, HTML stripped.
- `consent`: required boolean `true`. Error: `"This field is required"`.

**Success Response (`201 Created`):**
```json
{
  "reference": "SW-2026-0001",
  "confirmationToken": "opaque-token-returned-once",
  "firstName": "Rohit",
  "email": "rohit@malhotrafurnishings.in"
}
```

**Error Responses:**
- `400 Bad Request`: `{ "error": "VALIDATION_ERROR", "fields": { "email": "Enter a valid email address" } }`
- `403 Forbidden`: missing or invalid CSRF token
- `429 Too Many Requests`: `{ "error": "RATE_LIMITED", "message": "Please wait before submitting again." }`

---

### `GET /api/v1/confirmations/{reference}/?token={confirmationToken}`
Returns confirmation details only when `token` matches the SHA-256 hash stored on the lead. Responses carry `Cache-Control: no-store`.

**Success Response (`200 OK`):**
```json
{
  "firstName": "Rohit",
  "email": "rohit@malhotrafurnishings.in",
  "reference": "SW-2026-0001"
}
```

**Error Response:**
- `404 Not Found`: `{ "error": "NOT_FOUND", "message": "Reference not found." }`

---

### `POST /api/v1/newsletter/`
Starts double opt-in subscription for *The Sourcing Note*. Always returns `202 Accepted` on valid payloads without revealing whether an email is already subscribed. Enforces `website` honeypot, `formStartedAt` (`>= 3s`), `newsletter` rate limit (`5/hour`), and optional Turnstile.

**Request Body:**
```json
{
  "email": "rohit@malhotrafurnishings.in",
  "consent": true,
  "consentTextVersion": "newsletter-2026-12-05",
  "website": "",
  "formStartedAt": "<signed-timestamp>"
}
```

**Success Response (`202 Accepted`):**
```json
{
  "accepted": true
}
```
When `DEMO_MODE=True` and the subscriber is new or pending, the response also includes `"demoConfirmUrl": "/newsletter/confirm/<token>/"` so demo users can confirm without an outbound email server. `demoConfirmUrl` exists only in demo mode and is never returned when `DEMO_MODE=False` or when the subscriber is already confirmed. Consent wording version defaults to `"newsletter-2026-12-05"`.

Double opt-in web routes (`Cache-Control: no-store`):
- `GET /newsletter/confirm/{token}/` confirms subscriber and redirects to `/newsletter/confirmed/` (`noindex`).
- `GET /newsletter/unsubscribe/{token}/` marks unsubscribed and redirects to `/newsletter/unsubscribed/` (`noindex`).

---

### `POST /api/v1/intake/`
Creates a new 6-step diagnostic intake draft (`intake` rate limit: `120/hour`). Optionally links a valid booking confirmation via `leadReference` + `confirmationToken`.

**Success Response (`201 Created`):**
```json
{
  "draftId": "uuid",
  "resumeToken": "opaque-resume-token"
}
```

### `GET /api/v1/intake/{draftId}/` and `PUT /api/v1/intake/{draftId}/`
Both require header `X-Resume-Token: {resumeToken}` (returns `404` if missing or invalid).

`PUT` request body:
```json
{
  "step": 3,
  "data": { "skipStep3": false, "inputs": {} },
  "skipped": false
}
```

`PUT` response (`200 OK`): `{ "saved": true, "step": 3, "skippedSteps": [] }`

### `POST /api/v1/intake/{draftId}/submit/`
Requires `X-Resume-Token`. Attaches to a valid lead via `(leadReference, confirmationToken)` or creates a `Lead` with `source="intake"` from contact details in the payload/data, marks the draft submitted, emails the team notification, and returns `200 OK`:
```json
{
  "reference": "SW-2026-0001"
}
```

**Error Responses:**
- `400 Bad Request` (when no lead reference and no contact details are provided): `{ "error": "A contact request is needed before the intake can be submitted." }`
- `429 Too Many Requests`: `{ "error": "RATE_LIMITED", "message": "Please wait before submitting again." }`

---

### `POST /api/v1/fit-checks/`
Stores anonymous Quick Fit Check results (`answers`, `result`, `recommendedStages`) with no PII and no IP hash (`fit_checks` rate limit: `60/hour`).

**Success Response (`201 Created`):**
```json
{
  "saved": true,
  "id": 1
}
```
