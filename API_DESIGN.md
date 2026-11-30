# API design (MVP)

- `GET /health` public service health.
- `POST /api/auth/register` citizen registration.
- `POST /api/auth/login`, `POST /api/auth/logout`, `GET /api/auth/me`.
- `GET /api/public/summary` public aggregate counts and safety disclaimer.
- `GET /api/villages`, `GET /api/stations` authenticated and village-scoped.
- `POST /api/admin/villages`, `POST /api/admin/stations`, `POST /api/admin/devices` authorized admin actions.
- `POST /api/device/readings` bearer device credential ingestion.
- `GET /api/readings/latest`, `GET /api/alerts`, `PATCH /api/alerts/{id}` authenticated and scoped.

Interactive OpenAPI docs are available at `/docs` in development. Validate all payloads and use pagination before production.
