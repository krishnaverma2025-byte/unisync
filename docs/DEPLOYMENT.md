# Deployment

Frontend: npm ci && npm run build in frontend; publish dist using Vercel or an equivalent static host. Set VITE_API_URL to your backend HTTPS origin before building. Configure SPA fallback if your host requires it.

Backend: build backend/Dockerfile, or pip install -r requirements.txt and run uvicorn app.main:app --host 0.0.0.0 --port "$PORT" from backend. Set DATABASE_URL (postgresql+psycopg scheme), JWT_SECRET (random persistent value), CORS_ORIGINS (comma-separated exact frontend origins). Startup applies additive schema migration; back up production data and test migration on a copy first. Health: GET /health.

Demo data is optional: set DEMO_PASSWORD locally and run python -m app.seed. Never seed production automatically. PostgreSQL compose requires locally supplied POSTGRES_PASSWORD. No deployment credentials or verified public application URL are available. CI configuration exists; remote execution status must be checked on GitHub.
