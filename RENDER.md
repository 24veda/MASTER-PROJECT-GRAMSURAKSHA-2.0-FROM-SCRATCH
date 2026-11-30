# Render deployment outline

1. Push this folder as a new GitHub repository; do not push the old GRAMSURAKSHA-10 directory.
2. Create a PostgreSQL database on the hosting provider.
3. Create a Python web service with root directory `backend`, build command `pip install -r requirements.txt`, start command `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
4. Set `DATABASE_URL`, a strong random `SECRET_KEY`, `APP_ENV=production`, `CORS_ORIGINS` to the deployed frontend origin, and bootstrap admin values only for initial setup. Remove bootstrap credentials after account creation.
5. Create a static site for `frontend`; build command `npm install && npm run build`, publish directory `dist`; set `VITE_API_URL` to the API origin and rebuild.
6. Configure HTTPS, database backups, monitoring, rate limiting and persistent sessions before real use.

The current backend's sessions are in process memory and are lost on restart; therefore this exact build is not suitable for production login persistence. Free/sleeping services can delay requests and cannot guarantee continuous flood monitoring. No SMS/email provider or worker is configured.
