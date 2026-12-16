# Event Management API

A small Flask REST API for creating, updating and deleting events.
Data is stored in memory, so it resets when the server restarts.

## Setup

```bash
pip install flask   # or: pipenv install && pipenv shell
python app.py
```

The server runs at `http://localhost:5000`.

## Routes

| Method | Route | Purpose | Success | Errors |
|---|---|---|---|---|
| POST | `/events` | Create an event | 201 | 400 |
| PATCH | `/events/<id>` | Update an event's title | 200 | 400, 404 |
| DELETE | `/events/<id>` | Remove an event | 204 | 404 |

A 400 means the `title` is missing or blank. A 404 means no event has that id.

## Examples

These use bash syntax (macOS, Linux, Git Bash).

### Create

```bash
curl -i -X POST http://localhost:5000/events \
  -H "Content-Type: application/json" -d '{"title": "Hackathon"}'
```

Response `201`: `{"id": 3, "title": "Hackathon"}`

### Update

```bash
curl -i -X PATCH http://localhost:5000/events/1 \
  -H "Content-Type: application/json" -d '{"title": "Hackathon 2025"}'
```

Response `200`: `{"id": 1, "title": "Hackathon 2025"}`

### Delete

```bash
curl -i -X DELETE http://localhost:5000/events/2
```

Response `204`: empty body

### Error

Deleting event 2 a second time returns `404`: `{"error": "Event not found"}`