# API reference

Full generated schema: [openapi.json](openapi.json). Interactive local documentation: http://127.0.0.1:8000/docs. Bearer JWT required except registration, login and health. Administrative routes enforce coordinator role.

POST /meetups/{id}/rsvp accepts status accepted or declined. Only the authenticated invited user may respond. Conflicting acceptance returns 409. GET /meetups includes my_status.
