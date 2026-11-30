# Threat model and security checklist

## Assets
User accounts, village boundaries, device credentials, sensor history, alert records, location metadata and service secrets.

## Threats
Credential stuffing; session theft; cross-village access; stolen device token; replay/duplicate telemetry; malicious sensor values; SQL/XSS injection; public exposure of personal data; denial of service; secret leakage; false confidence from stale data.

## MVP controls
Argon2 password hashing, server-side role checks, device token hashes, per-device identity, duplicate reading constraint, Pydantic validation, parameterized ORM, CORS allowlist, no public private-data endpoints, stale-reading status.

## Required before production
Persistent sessions and rotation; CSRF design for cookie auth; login throttling/rate limiting; lockout policy; email verification and reset; audit trail; TLS enforcement; secret manager; device credential rotation/revocation; request size limits; upload scanning; security headers; dependency scanning; penetration test; data retention and privacy review; tested backup restore.
