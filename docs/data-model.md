# Sourcewright Advisory - Data Model

All backend models are managed inside Django apps under `server/`: `leads`, `newsletter`, and `intake`. Sensitive identifiers (visitor IPs and opaque lookup tokens) are stored exclusively as salted or SHA-256 hashes; raw IPs and plain confirmation/resume/unsubscribe tokens are never persisted.

---

## 1. `leads_leadsequence` (`leads.LeadSequence`)

Per-calendar-year atomic counter backing `SW-YYYY-NNNN` references (`next_lead_reference`).

| Column | Type | Constraints / Notes |
| :--- | :--- | :--- |
| `id` | `BigAutoField` | Primary key |
| `year` | `PositiveIntegerField` | Unique calendar year |
| `last_number` | `PositiveIntegerField` | Incremented atomically with `UPDATE ... RETURNING` inside `transaction.atomic()` |

---

## 2. `leads_lead` (`leads.Lead`)

Stores scoping call requests from `/contact/`, `/quick-fit-check/`, and `/diagnostic-intake/`.

| Column | Type | Constraints / Notes |
| :--- | :--- | :--- |
| `id` | `BigAutoField` | Primary key |
| `reference` | `CharField(16)` | Unique, indexed; format `SW-YYYY-NNNN` |
| `full_name` | `CharField(120)` | Required; HTML stripped |
| `role` | `CharField(120)` | Optional |
| `company` | `CharField(160)` | Required |
| `city_state` | `CharField(120)` | Optional |
| `phone` | `CharField(32)` | Required; Indian 10-digit formats (`+91`, spaces/dashes tolerated) |
| `email` | `EmailField(254)` | Required, lowercased |
| `message` | `TextField(4000)` | Optional |
| `source` | `CharField(20)` | `contact`, `quick_fit`, or `intake` |
| `status` | `CharField(20)` | `new`, `contacted`, `scoped`, `proposal`, `won`, `lost`, `spam` (default `new`) |
| `notes` | `TextField` | Admin-only internal notes |
| `is_demo` | `BooleanField` | Mirrors `DEMO_MODE` at creation time |
| `consent_given` | `BooleanField` | Required `True` on submission |
| `consent_text_version` | `CharField(32)` | Privacy policy version identifier (default `"2026-10-01"`) |
| `consent_at` | `DateTimeField` | UTC consent timestamp |
| `ip_hash` | `CharField(64)` | Salted SHA-256 hex digest (`IP_HASH_SALT`) |
| `user_agent` | `CharField(200)` | Truncated request User-Agent |
| `confirmation_token_hash` | `CharField(64)` | SHA-256 hash of confirmation token (plain token returned once) |
| `confirmation_email_status` | `CharField(32)` | `pending`, `sent`, `logged_demo`, `skipped_visitor`, `failed` |
| `created_at` | `DateTimeField` | Auto-set on create |
| `updated_at` | `DateTimeField` | Auto-updated on save |

---

## 3. `newsletter_newslettersubscriber` (`newsletter.NewsletterSubscriber`)

Double opt-in subscriber records for *The Sourcing Note*.

| Column | Type | Constraints / Notes |
| :--- | :--- | :--- |
| `id` | `BigAutoField` | Primary key |
| `email` | `EmailField(254)` | Unique, lowercased |
| `status` | `CharField(20)` | `pending`, `confirmed`, `unsubscribed` |
| `confirm_token_hash` | `CharField(64)` | SHA-256 hash, indexed |
| `unsubscribe_token_hash` | `CharField(64)` | SHA-256 hash, indexed |
| `consent_at` | `DateTimeField` | Nullable UTC timestamp |
| `consent_text_version` | `CharField(32)` | Default `"2026-10-01"` |
| `confirmed_at` | `DateTimeField` | Nullable UTC confirmation timestamp |
| `ip_hash` | `CharField(64)` | Salted SHA-256 hex digest |
| `is_demo` | `BooleanField` | Mirrors `DEMO_MODE` |
| `created_at` | `DateTimeField` | Auto-set on create |

---

## 4. `intake_intakedraft` (`intake.IntakeDraft`)

Step-keyed 6-step diagnostic intake persistence (`data` stores `{"step1": {...}, ..., "step6": {...}}`).

| Column | Type | Constraints / Notes |
| :--- | :--- | :--- |
| `id` | `BigAutoField` | Primary key |
| `draft_id` | `UUIDField` | Unique UUID4, indexed |
| `resume_token_hash` | `CharField(64)` | SHA-256 hash verified via `X-Resume-Token` header |
| `lead` | `ForeignKey(Lead)` | Nullable FK (`SET_NULL`), attached on link or submit |
| `data` | `JSONField` | Step-keyed JSON answers |
| `current_step` | `PositiveSmallIntegerField` | `1` to `6` |
| `status` | `CharField(20)` | `draft` or `submitted` |
| `skipped_steps` | `JSONField` | List of skipped step integers |
| `is_demo` | `BooleanField` | Mirrors `DEMO_MODE` |
| `created_at` | `DateTimeField` | Auto-set on create |
| `updated_at` | `DateTimeField` | Auto-updated on save |
| `submitted_at` | `DateTimeField` | Nullable UTC completion timestamp |

---

## 5. `leads_fitcheckresult` (`leads.FitCheckResult`)

Anonymous Quick Fit Check outcome telemetry (no personal data, no IP hash).

| Column | Type | Constraints / Notes |
| :--- | :--- | :--- |
| `id` | `BigAutoField` | Primary key |
| `answers` | `JSONField` | Answers keyed `q1` through `q6` |
| `result` | `CharField(80)` | Evaluated fit outcome string |
| `recommended_stages` | `JSONField` | List of priority stage names |
| `created_at` | `DateTimeField` | Auto-set on create |
