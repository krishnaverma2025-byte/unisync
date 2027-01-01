# Database schema

Generated from SQLAlchemy metadata; foreign keys remain enforced in SQLite and PostgreSQL.

## departments

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| name | VARCHAR | False |  |

## rooms

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| name | VARCHAR | False |  |
| kind | VARCHAR | False |  |
| capacity | INTEGER | False |  |

## slots

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| day | INTEGER | False |  |
| system | VARCHAR | False |  |
| code | VARCHAR | False |  |
| label | VARCHAR | False |  |
| period | INTEGER | False |  |
| block | VARCHAR | False |  |
| start | INTEGER | False |  |
| end | INTEGER | False |  |

## timetables

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| name | VARCHAR | False |  |
| published | BOOLEAN | False |  |
| solver_status | VARCHAR | False |  |

## working_days

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| day | INTEGER | False |  |
| enabled | BOOLEAN | False |  |

## courses

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| name | VARCHAR | False |  |
| department_id | INTEGER | False | departments.id |

## subjects

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| code | VARCHAR | False |  |
| name | VARCHAR | False |  |
| department_id | INTEGER | False | departments.id |
| kind | VARCHAR | False |  |
| credits | INTEGER | False |  |
| difficulty | INTEGER | False |  |

## semesters

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| course_id | INTEGER | False | courses.id |
| number | INTEGER | False |  |
| academic_year | VARCHAR | False |  |

## sections

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| name | VARCHAR | False |  |
| department_id | INTEGER | False | departments.id |
| size | INTEGER | False |  |
| semester_id | INTEGER | True | semesters.id |

## users

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| name | VARCHAR | False |  |
| email | VARCHAR | False |  |
| password_hash | VARCHAR | False |  |
| role | VARCHAR | False |  |
| section_id | INTEGER | True | sections.id |
| share_busy | BOOLEAN | False |  |

## events

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| user_id | INTEGER | False | users.id |
| title | VARCHAR | False |  |
| day | INTEGER | False |  |
| start | INTEGER | False |  |
| end | INTEGER | False |  |

## faculty

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| name | VARCHAR | False |  |
| department_id | INTEGER | False | departments.id |
| user_id | INTEGER | True | users.id |
| max_classes_day | INTEGER | False |  |
| max_classes_week | INTEGER | False |  |

## friendships

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| requester_id | INTEGER | False | users.id |
| recipient_id | INTEGER | False | users.id |
| status | VARCHAR | False |  |

## meetups

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| creator_id | INTEGER | False | users.id |
| title | VARCHAR | False |  |
| day | INTEGER | False |  |
| start | INTEGER | False |  |
| end | INTEGER | False |  |

## registrations

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| user_id | INTEGER | False | users.id |
| slot_id | INTEGER | False | slots.id |

## assignments

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| faculty_id | INTEGER | False | faculty.id |
| subject_id | INTEGER | False | subjects.id |
| section_id | INTEGER | False | sections.id |
| weekly_sessions | INTEGER | False |  |
| periods | INTEGER | False |  |

## availability

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| faculty_id | INTEGER | False | faculty.id |
| status | VARCHAR | False |  |
| day | INTEGER | False |  |
| start | INTEGER | False |  |
| end | INTEGER | False |  |

## constraints

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| name | VARCHAR | False |  |
| severity | VARCHAR | False |  |
| rule | VARCHAR | False |  |
| faculty_id | INTEGER | True | faculty.id |
| subject_id | INTEGER | True | subjects.id |
| section_id | INTEGER | True | sections.id |
| value | INTEGER | False |  |
| weight | INTEGER | False |  |
| enabled | BOOLEAN | False |  |

## meetup_members

| Column | Type | Nullable | Reference |
|---|---|---|---|
| status | VARCHAR | False |  |
| id | INTEGER | False |  |
| meetup_id | INTEGER | False | meetups.id |
| user_id | INTEGER | False | users.id |

## entries

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| timetable_id | INTEGER | False | timetables.id |
| assignment_id | INTEGER | False | assignments.id |
| room_id | INTEGER | False | rooms.id |
| day | INTEGER | False |  |
| start | INTEGER | False |  |
| end | INTEGER | False |  |
| codes | VARCHAR | False |  |

## change_requests

| Column | Type | Nullable | Reference |
|---|---|---|---|
| id | INTEGER | False |  |
| user_id | INTEGER | False | users.id |
| timetable_id | INTEGER | False | timetables.id |
| entry_id | INTEGER | True | entries.id |
| reason | VARCHAR | False |  |
| status | VARCHAR | False |  |
| admin_note | VARCHAR | False |  |
