# Database design

Implemented entities: users, villages, stations, devices, readings, alerts. Readings have unique `(device_id, reading_uid)` to reject retransmission duplicates. Timestamps are expected timezone-aware; normalize to UTC in a production migration.

Planned additions: persistent sessions, roles/permissions tables, households and memberships, sensor registry, heartbeats, sensor-health events, risk assessment history, alert event history, notification attempts, emergency contacts, citizen reports, SOS requests, inspections, audit logs, settings and AI audit records.

Production tasks: Alembic migrations, retention policy, indexes tuned against real query plans, encrypted backups, restore drills, row-level village authorization tests.
