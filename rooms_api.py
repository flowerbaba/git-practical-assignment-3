"""SRA-5: API endpoint GET /rooms/available."""
from datetime import datetime
from flask import Flask, jsonify, request

from room_search import search_rooms

app = Flask(__name__)


@app.get("/rooms/available")
def available_rooms():
    start = datetime.fromisoformat(request.args["start"])
    end = datetime.fromisoformat(request.args["end"])
    size = int(request.args.get("group_size", 1))
    rooms = search_rooms(start, end, size)
    return jsonify([r["name"] for r in rooms])


if __name__ == "__main__":
    app.run(debug=True)
