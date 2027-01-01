# Test report

Actual local execution: `cd backend && .venv/bin/python -m pytest -q`: **34 passed**, one upstream Starlette/AnyIO deprecation warning, 36.93 seconds. `cd frontend && npm run build`: passed, 1579 modules transformed. `python -m compileall -q app`: passed.

New regressions: invitees remain free until consent; only invited users respond; repeat acceptance is idempotent; declining releases time; accepting after a personal conflict returns 409; legacy membership migration is additive/idempotent and does not invent consent; every laboratory boundary and theory count; rejected mixed-system import preserves previous registrations.

Not executed: browser E2E, PostgreSQL integration, container build, remote CI, deployed URL verification. No claim of v1 acceptance is supported by these results alone.
