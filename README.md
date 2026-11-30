# GRAMSURAKSHA 2.0

Independent starter implementation for a village flood-monitoring and community-safety platform. This folder is separate from `GRAMSURAKSHA-10`; no old project files are imported or modified.

## Current implementation status

This ZIP is a runnable **foundation / MVP**, not a certified public-warning service or production-ready disaster-management system. It includes a FastAPI API, SQLite development persistence (PostgreSQL supported through `DATABASE_URL`), hashed-password authentication, role-aware endpoints, device-token ingestion, duplicate protection, data-quality checks, configurable station thresholds, risk assessments, alerts, basic React UI, ESP32 protocol template, docs and tests.

Not yet implemented or verified: full four-portal feature coverage, password-reset/email delivery, SMS/push delivery, production-grade session/CSRF deployment review, GIS layers, complete Tamil translations, PWA offline queue, AI provider integration, full PDF reports, real hardware testing, backup automation, and independent security audit. Do not use as the sole source for emergency decisions.

## Quick start (Windows PowerShell)

1. Install Python 3.11+ and Node.js 20+.
2. Open this folder in VS Code.
3. Backend:

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

API docs: http://127.0.0.1:8000/docs

4. Frontend, in a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open the Vite URL shown in the terminal. Set `VITE_API_URL=http://127.0.0.1:8000` in `frontend/.env` if needed.

## First administrator

For local development only, set `BOOTSTRAP_ADMIN_EMAIL` and `BOOTSTRAP_ADMIN_PASSWORD` in `backend/.env` before starting the API. The bootstrap account is created once if it does not exist. Use a unique strong password and never commit `.env`.

## Device onboarding

Create a device through the super-admin-only `POST /api/admin/devices` endpoint. The API returns the device token once; store it securely in that device's provisioning process. Send readings to `POST /api/device/readings` with `Authorization: Bearer <device-token>`. No GPIO pin assumptions are made. Complete `firmware/esp32/config.h` only after confirming the exact ESP32 board, sensor models, wiring, voltage levels and supply.

## Database

SQLite is the default for local development. For hosted use, set `DATABASE_URL` to a PostgreSQL SQLAlchemy URL (for example `postgresql+psycopg://...`) and run `alembic upgrade head` after migrations have been added. The current MVP creates tables at startup for convenience; formal Alembic migration history is a remaining production task.

## Deployment caution

A sleeping/free web service is not suitable for dependable continuous monitoring or time-critical escalation. Use an always-on API, managed PostgreSQL, durable worker/queue, HTTPS, secret rotation, monitoring and tested backups. Notification delivery is not configured in this starter. Never describe an alert as officially confirmed unless an authorized authority confirms it.
