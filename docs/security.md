# Security

Security and privacy requirements for Farm2Local, how they are met, how they were found and
verified, and what is still open. It was used as context when building and reviewing the
assignment improvement.

## What is protected

| Asset | Threat | Requirement |
| ----- | ------ | ----------- |
| Accounts | Password theft or guessing | Hashed passwords; throttled login; no account enumeration |
| Customers' locations | Farmers or logs learning where customers live | Never sent to farmers; kept out of logs and analytics |
| Other users' data | One user reading or changing another's reservations, farms, offers or notifications | Ownership checked by the API on every request |
| Stock, capacity, offer status | Simultaneous requests corrupting counts | Database locks and constraints |
| The signing key and database password | Leaking through the repository or logs | Only in `.env`; refused if left at the example; never printed |
| The service | Oversized requests, error pages that expose internals | Size limit; generic errors |

## Controls

| Area | Control | Where | Verified by |
| ---- | ------- | ----- | ----------- |
| Passwords | Argon2id hashes, 8 to 128 characters, never returned | `backend/app/services/security.py` | `test_auth.py` |
| Login | Same answer and the same hashing work for unknown emails and wrong passwords | `services/auth.py` | `test_auth.py` |
| Guessing | 5 failures per email or 50 per client in 15 minutes, then `429` with `Retry-After`; checked before the password | `services/login_throttle.py` | `test_login_throttle.py`, `test_security_hardening.py` |
| Tokens | HS256 only, `sub` and `exp` required, user reloaded on every request, impossible ids refused | `services/security.py`, `dependencies/auth.py` | `test_security.py`, `test_security_hardening.py` |
| Signing key | At least 32 characters, not the example value; settings errors never print values | `config.py` | `test_security_hardening.py` |
| Authorization | Role and ownership dependencies on every protected route; foreign ids give `403` or `404` | `app/dependencies` | Tests for every feature |
| Mass assignment | Request schemas list exactly what a caller may set; owner, farm, status and stock come from the server | `app/schemas` | `test_farms.py`, `test_products.py` and others |
| Validation errors | `422` lists type, location and message only; submitted values never echoed | `app/errors.py` | `test_security_hardening.py` |
| Unexpected errors | `500` with fixed text; the cause goes to the server log | `app/errors.py` | `test_security_hardening.py` |
| Request size | Bodies over 1 MiB refused with `413` before parsing, with or without `Content-Length` | `middleware/body_size_limit.py` | `test_body_size_limit.py` |
| Headers | `nosniff`, `X-Frame-Options: DENY`, `no-referrer`, `no-store` on every response | `middleware/security_headers.py` | `test_security_hardening.py` |
| Cross-origin | No CORS; the frontend uses a same-origin proxy | `vite.config.ts` | `test_security_hardening.py` |
| SQL injection | Every application query binds values as parameters through SQLAlchemy | `app/services` | Code review |
| Privacy: demand | Farmers see totals per crop; matching uses locations rounded to about 0.7 miles | `services/crop_requests.py` | `test_demand.py`, `test_crop_requests.py` |
| Privacy: logs | Query strings, which carry search coordinates, removed from the access log | `log_redaction.py` | `test_security_hardening.py` |
| Privacy: analytics | Browsing events carry no user; only a one-decimal region leaves the database | `services/application_events.py`, `data-pipeline/ingestion` | `test_application_events.py`, pipeline end-to-end test |
| Photos | Crop-update images are `https` links, never embedded, so their host cannot track readers | `schemas/crop_update.py`, `CropJourney.tsx` | `test_crop_updates.py` |
| Secrets | `.env` ignored by version control; `.env.example` has placeholders only | `.gitignore` | Secrets scan |
| Dependencies | Exact versions; new releases avoided until two weeks old; audits | `requirements*.txt`, `package-lock.json` | `pip-audit`, `npm audit` (2026-10-15: none found) |

## The assignment improvement: privacy analysis

New grow offers now notify customers whose requests they answer (FR-30 to FR-34). The
question was whether that could tell a farmer anything new about customers.

- **Recipients are chosen on the server** by the same query as the demand totals, using the
  rounded location. Their ids are never returned: the offer-creation response is unchanged.
  Tested: AC-8 checks that nothing in the farmer's responses names the customer.
- **The farmer could already see the count.** The number of customers told equals the
  "customers interested" figure the farmer saw before creating the offer, so the
  notification adds nothing the farmer can observe.
- **Notifications belong to their recipient.** Reading or marking another user's
  notification gives `404` (AC-8).
- **All or nothing.** The notifications are written in the offer's transaction, so a failed
  offer cannot leave messages about an offer that does not exist (AC-7).
- **Volume.** At most one notification per customer per offer. A farmer who creates several
  offers for the same crop notifies the same customers once for each. That is accepted as
  useful, not abusive, but it is a known limitation.

## Review history

| Date | Review | Findings |
| ---- | ------ | -------- |
| 2026-10-15 | Phase 8 security review against the running application | 7 problems, all fixed with tests: rejected passwords echoed in `422` bodies; 5 MB bodies parsed; unlimited login attempts; customer coordinates in the access log; the example signing key accepted; no security headers; plain-text `500` errors |
| 2026-10-15 | Phase 8, the agent's own review of its fixes | `500` responses bypassed the security headers; fixed |
| 2026-10-15 | Phase 10 secrets scan of every project file | No real secrets outside the ignored `.env`. The first scan was accidentally case-sensitive and was re-run |
| 2026-10-15 | Phase 10 setup verification | Settings errors printed a rejected signing key in plain text; fixed with a test |
| 2026-11-12 | Assignment improvement | Privacy analysis above; tests AC-7 and AC-8 |

## Known limitations

- The access token is kept in `localStorage`, so script running in the page could read it.
  An `HttpOnly` cookie with refresh tokens would remove that risk.
- Login throttling is held in one process's memory. Behind Docker's port mapping every
  client appears to come from one address, so the per-client limit is shared locally.
- There is no HTTPS, Content-Security-Policy or HSTS in local development; those belong on
  the server that would host a deployment.
- Product search is public and writes analytics events, and it has no rate limit.
- The analytics pipeline connects with the application's database user; its transactions are
  read-only, but a dedicated read-only role would be better.
