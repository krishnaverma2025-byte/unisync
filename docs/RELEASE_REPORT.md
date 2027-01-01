# Release qualification report

**Not release-ready. Version remains 0.2.0.** Branch: feature/unisync-final-release.

Completed: meetup RSVP with safe legacy migration and guest conflict recheck, UI invitation responses, atomic overlap rejection for student imports, email minimization in search, production API configuration, CI and backend container definition. Inherited academic optimizer and CRUD retained.

Verification: 34 backend tests passed; frontend production build and Python compilation passed. See TEST_REPORT.md. Release audit lists unfinished features and qualification gaps. No tag, merge, public deployment or production security claim is made.

Remaining: date calendar/exception engine; partial-group ranking and travel buffers; archived/validated lifecycle; student manual metadata; complete admin UX; authentication throttling; PostgreSQL and concurrent-write testing; frontend automated/E2E tests; expanded demonstration dataset. Deployment needs hosting credentials and a provisioned PostgreSQL database. Browser testing was not attempted in this iteration. These are incomplete work, not infrastructure failures.

Run: backend virtualenv installation per README; set local DEMO_PASSWORD for optional seed; `cd backend && .venv/bin/python -m app.seed`; start backend via `.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000`; start frontend via `cd frontend && npm ci && npm run dev`. Production configuration is in DEPLOYMENT.md.
