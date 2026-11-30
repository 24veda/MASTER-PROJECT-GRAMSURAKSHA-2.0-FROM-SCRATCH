# ESP32 firmware integration template

GPIO-specific firmware is intentionally not finalized. Confirm exact ESP32 board, sensor models, pin map, voltage/power design and device count first. Do not copy guessed pin numbers into hardware.

Protocol: HTTPS `POST /api/device/readings`, bearer token issued once by the super-admin device-registration endpoint. JSON fields: `reading_uid` (stable unique ID), `measurement`, `value`, `unit`, timezone-aware `device_time`, `valid`, `quality_note`, optional `rssi`, `firmware_version`. The API rejects duplicate `(device, reading_uid)` pairs and requires a timezone in device_time.

Before field deployment add certificate validation with a trusted CA, secure credential provisioning/storage, persistent bounded offline queue, retry/backoff, monotonic sequence/unique IDs, watchdog, sensor-specific calibration and electrical protection. Never commit a device token.
