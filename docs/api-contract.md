# Sourcewright Advisory - Backend API Contract (`/api/v1`)

This document defines the planned JSON API consumed by `web/assets/js/core/api.js` when `SW_CONFIG.API_BASE` is configured for production (`MODE: "live"`). All endpoints use JSON (`Content-Type: application/json`) over HTTPS.

---

## 1. Endpoints

### `POST /api/v1/leads`
Submits a free 30-minute scoping call request from `contact.html`.

**Request Body:**
```json
{
  "fullName": "Rajesh Sharma",
  "role": "Owner or Managing Director",
  "company": "Sharma Woodworks",
  "cityState": "Panipat, Haryana",
  "phone": "+91 98765 43210",
  "email": "rajesh@sharmawood.com",
  "message": "Evaluating whether to partner on outer-region delivery.",
  "consent": true,
  "consentTextVersion": "2026-10-01"
}
```

**Validation Rules (mirrors client validation):**
- `fullName`: required, non-empty string (max 120 chars).
- `company`: required, non-empty string (max 160 chars).
- `phone`: required, non-empty string (7 to 25 chars).
- `email`: required, valid email format (`^[^\s@]+@[^\s@]+\.[^\s@]+$`).
- `role`: optional string.
- `cityState`: optional string.
- `message`: optional string (max 4,000 chars).
- `consent`: required boolean, must be `true`.
- `consentTextVersion`: required string identifying the privacy/consent wording version.

**Success Response (`201 Created`):**
```json
{
  "reference": "SW-2026-0142",
  "confirmationToken": "opaque-signed-token"
}
```

**Error Responses:**
- `400 Bad Request`: `{ "error": "VALIDATION_ERROR", "fields": { "email": "Enter a valid email address" } }`
- `429 Too Many Requests`: `{ "error": "RATE_LIMITED", "message": "Please wait before submitting again." }`

---

### `GET /api/v1/confirmations/{reference}?token={confirmationToken}`
Retrieves minimal non-sensitive confirmation details for `booking-confirmation.html`.

**Success Response (`200 OK`):**
```json
{
  "reference": "SW-2026-0142",
  "firstName": "Rajesh",
  "email": "rajesh@sharmawood.com"
}
```

**Error Responses:**
- `401 Unauthorized` / `403 Forbidden`: invalid or expired `token`.
- `404 Not Found`: `{ "error": "NOT_FOUND", "message": "Reference not found." }`

---

### `POST /api/v1/newsletter`
Subscribes an email address to *The Sourcing Note* from `insights.html`.

**Request Body:**
```json
{
  "email": "rajesh@sharmawood.com"
}
```

**Validation Rules:**
- `email`: required, valid email format (`^[^\s@]+@[^\s@]+\.[^\s@]+$`).

**Success Response (`202 Accepted`):**
```json
{
  "accepted": true
}
```

**Error Responses:**
- `400 Bad Request`: `{ "error": "VALIDATION_ERROR", "message": "Enter a valid email address" }`
- `429 Too Many Requests`: `{ "error": "RATE_LIMITED" }`

---

### `PUT /api/v1/intake/{draftId}`
Saves partial progress for the 6-step diagnostic intake form (`diagnostic-intake.html`).

**Request Body:**
```json
{
  "step": 3,
  "data": {
    "skipStep3": false,
    "inputs": {
      "p1-business-name": "Sharma Woodworks"
    }
  }
}
```

**Validation Rules:**
- `step`: integer between `1` and `6`.
- `data`: JSON object containing step field values.

**Success Response (`200 OK`):**
```json
{
  "saved": true,
  "step": 3
}
```

**Error Responses:**
- `400 Bad Request`: invalid step or malformed payload.
- `404 Not Found`: unknown `draftId`.

---

### `POST /api/v1/intake/{draftId}/submit`
Finalizes and submits the completed diagnostic intake.

**Request Body:**
```json
{
  "businessName": "Sharma Woodworks",
  "data": {
    "skipStep3": false,
    "inputs": {}
  }
}
```

**Success Response (`200 OK`):**
```json
{
  "reference": "SW-2026-0142"
}
```

**Error Responses:**
- `400 Bad Request`: `{ "error": "VALIDATION_ERROR", "message": "Draft incomplete." }`
- `404 Not Found`: unknown `draftId`.

---

## 2. Security, Privacy & Operational Notes

- **Consent Record:** Every `POST /api/v1/leads` submission must persist a consent audit record containing UTC timestamp, `consentTextVersion`, and client IP address.
- **Spam Protection:** Apply a hidden honeypot field on public forms, per-IP rate limiting (e.g., 5 requests/minute on `/leads` and `/newsletter`), and server-verified CAPTCHA if automated abuse occurs.
- **Email Notification:** On valid `POST /api/v1/leads`, enqueue an internal notification to `hello@sourcewright.in` and a confirmation email to the submitter.
- **CORS:** Restrict `Access-Control-Allow-Origin` to the production website origin only.
- **No PII in Browser Storage in Production:** In `MODE: "live"`, do not store names, emails, phone numbers, or intake answers in `sessionStorage` or `localStorage`; pass only the opaque `reference` and short-lived `confirmationToken` via URL or HTTP-only session cookie.
