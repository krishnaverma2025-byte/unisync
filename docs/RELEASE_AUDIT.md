# Release audit

Branch: feature/unisync-final-release. Starting commit: 803b182. Working tree was clean; remote main fetched before changes. Current version remains 0.2.0; no release tag is authorized by the present evidence.

## Existing implementation
React/Vite/Tailwind frontend; FastAPI/SQLAlchemy; SQLite/PostgreSQL configuration; Argon2/JWT and role checks. Academic CRUD, faculty availability and requests, CP-SAT alternatives, independent timetable validation, draft editing, publication protection, analytics and PDF/Excel exports already exist. VIT template has 55 theory and 60 lab occurrences, with actual-clock intervals and repeated-code imports. Friends and interval intersection exist.

## Findings and remediation
P0: meetup creation reserved invitees without consent. Added invited/accepted/declined responses, ownership checks, conflict recheck and UI actions. Legacy memberships migrate to invited rather than inventing consent; organizer remains busy.
P0: imported slot combinations lacked overlap rejection. Added pre-write half-open interval validation and atomic regression coverage.
Privacy: people search exposed emails unnecessarily; removed them.
Deployment: production frontend hardcoded /api; added VITE_API_URL. Added backend Dockerfile and CI.

## Remaining qualification work
Date-aware academic calendars, holidays and exceptions; partial-group ranking, travel buffers, manual course metadata; explicit timetable archived/validated states; comprehensive frontend automation; PostgreSQL integration and concurrent-write tests; authentication throttling; full CRUD usability improvements; expanded demo data. This audit is preliminary, not a claim that every implementation path has been reviewed.

## Baseline evidence
Prior recorded baseline: 30 passing backend tests and frontend build. First execution in this mission was after RSVP changes: 31 passed. No clean pre-change test run was captured in this mission. Dependencies already installed; dependency installation was not repeated.
