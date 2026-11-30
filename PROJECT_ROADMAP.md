# Development roadmap

- [x] Independent repository structure and baseline docs
- [x] FastAPI service, SQLAlchemy models and health endpoint
- [x] Argon2 password hashing and basic login/register
- [x] Role-scoped village/station/readings/alerts endpoints
- [x] Device bearer token hashing and reading ingestion/deduplication
- [x] Station-configurable threshold assessment and stale status helper
- [x] Basic React dashboard and API connection
- [x] Initial risk unit tests
- [ ] Persistent database sessions, Alembic migrations, throttling, CSRF review
- [ ] Full citizen/operator/village-admin/super-admin workflows and audit events
- [ ] ESP32 firmware for confirmed board/sensors/pins; offline queue + TLS CA validation
- [ ] Worker, escalation and provider-confirmed notifications
- [ ] GIS map with verified coordinates; privacy-safe location display
- [ ] Tamil-reviewed emergency translations and complete i18n
- [ ] PWA offline behavior, conflict-safe submissions
- [ ] AI integration with authorization-filtered context and fallback
- [ ] Reports, exports, backup/restore, monitoring, security audit
- [ ] Real hardware, field and deployment validation
