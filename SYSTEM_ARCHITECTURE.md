# System architecture

## Logical flow
ESP32 sensors -> HTTPS ingestion API -> validation/deduplication -> persistent readings -> deterministic station rule assessment -> alert records -> role-scoped dashboards. The optional AI layer is explanatory only and must not control alert generation.

## Components
- React + TypeScript SPA: public preview and authenticated data views.
- FastAPI: authentication, role checks, device ingestion, data APIs.
- SQLAlchemy: SQLite development / PostgreSQL production.
- Future worker: notification retries, escalation timers, scheduled reports. Not included as a functioning service yet.
- ESP32: device-authenticated HTTPS sender; GPIO details depend on verified hardware.

## Trust boundaries
Browser is untrusted. All permissions are checked in the API. Device credentials are separate from user credentials. Public summary contains counts only. Private household data is not exposed by this MVP.

## Availability
Device-side buffering and PWA cache are protocol/design requirements but not yet implemented. A sleeping host cannot guarantee timely monitoring.
