# Architecture

```mermaid
flowchart LR
  React -->|JWT REST| FastAPI
  FastAPI --> SQLAlchemy
  SQLAlchemy --> Database[(SQLite or PostgreSQL)]
  FastAPI --> CPSAT[OR-Tools CP-SAT]
  FastAPI --> Intervals[Clock interval engine]
```
Institutional generation schedules teaching assignments. Student imports map registered codes independently. Common availability uses merged actual clock intervals. The application is constraint optimization, not a trained machine-learning model. The optional language parser is local pattern matching.
