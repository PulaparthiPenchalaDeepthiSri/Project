from flask import Flask, request, jsonify, send_from_directory, send_file
from flask_socketio import SocketIO, emit
from pathlib import Path
import uuid
import json

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

# Store latest driver locations in memory
latest_locations = {}   # { trip_id: {lat, lon} }


# -----------------------------------------
# STATIC FILE ROUTES
# -----------------------------------------

@app.route('/js/<path:filename>')
def serve_js(filename):
    return send_from_directory(FRONTEND_DIR / "js", filename)

@app.route('/css/<path:filename>')
def serve_css(filename):
    return send_from_directory(FRONTEND_DIR / "css", filename)

@app.route('/')
def index():
    return send_file(FRONTEND_DIR / "index.html")

@app.route('/track')
def track():
    return send_file(FRONTEND_DIR / "track.html")

@app.route('/map')
def map_page():
    return send_file(FRONTEND_DIR / "map.html")


# -----------------------------------------
# CREATE TRACKING LINK
# -----------------------------------------

@app.route("/api/tracking/create", methods=["POST"])
def create_tracking_link():
    data = request.get_json()

    trip_id = str(uuid.uuid4())[:8]
    link = f"http://localhost:4000/track?id={trip_id}"

    return jsonify({"link": link, "trip_id": trip_id})


# -----------------------------------------
# RECEIVE GPS LOCATION FROM DRIVER
# -----------------------------------------
@socketio.on("send_location")
def receive_location(data):
    trip_id = data["trip_id"]
    lat = data["lat"]
    lon = data["lon"]

    # Save latest point
    latest_locations[trip_id] = {"lat": lat, "lon": lon}

    # Broadcast to all admin maps
    emit("update_admin_map", {"trip_id": trip_id, "lat": lat, "lon": lon}, broadcast=True)


# -----------------------------------------
# GET LATEST LOCATION FOR ANY TRIP
# -----------------------------------------

@app.route("/api/location/<trip_id>")
def get_latest_location(trip_id):
    if trip_id in latest_locations:
        return jsonify(latest_locations[trip_id])
    return jsonify({"lat": None, "lon": None})


# -----------------------------------------
# RUN SERVER
# -----------------------------------------

if __name__ == "__main__":
    print("🚀 Running on http://localhost:4000")
    socketio.run(app, host="0.0.0.0", port=4000)
