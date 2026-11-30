# Device protocol

HTTPS POST `/api/device/readings`; header `Authorization: Bearer <unique-device-token>`. Body contains stable reading UID, measurement slug, numeric value, unit, timezone-aware device timestamp, validity, quality note, optional RSSI and firmware version. Device identity maps to a station server-side; clients cannot choose another station.

The server stores server receipt time separately, rejects duplicate IDs, rejects missing timezone and unreasonable numeric bounds. A valid `water_level` measurement in `cm` is compared with station-configured thresholds. Thresholds are not universal; calibrate and document datum/reference before setting them.

Firmware requirements still outstanding: TLS CA verification, secure provisioning, offline queue, backoff, watchdog, sensor-specific validation and hardware-in-loop testing.
