from flask import Flask, jsonify, request

app = Flask(__name__)

class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

def find_event(event_id):
    """Return the event with this id, or None if it doesn't exist."""
    for event in events:
        if event.id == event_id:
            return event
    return None

def get_title():
    """Return the title from the JSON body, or None if missing or invalid."""
    
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return None
    return title.strip()

# Create a new event from JSON input
@app.route("/events", methods=["POST"])
def create_event():
    title = get_title()
    if title is None:
        return jsonify({"error": "A non-empty 'title' string is required"}), 400

    highest_id = 0
    for event in events:
        highest_id = max(highest_id, event.id)

    new_event = Event(highest_id + 1, title)
    events.append(new_event)
    return jsonify(new_event.to_dict()), 201

@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    event = find_event(event_id)
    if event is None:
        return jsonify({"error": "Event not found"}), 404

    title = get_title()
    if title is None:
        return jsonify({"error": "A non-empty 'title' string is required"}), 400

    event.title = title
    return jsonify(event.to_dict()), 200

@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    event = find_event(event_id)
    if event is None:
        return jsonify({"error": "Event not found"}), 404

    events.remove(event)
    
    return "", 204

if __name__ == "__main__":
    app.run(debug=True)