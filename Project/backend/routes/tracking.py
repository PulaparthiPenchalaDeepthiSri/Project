from flask import Blueprint, request, jsonify
import uuid
from database import get_conn
from socket_events import emit_gps_update

tracking_bp = Blueprint("tracking", __name__)

# ---------------------------
# Create tracking link
# ---------------------------
@tracking_bp.post("/tracking/create")
def create_tracking():
    data = request.json
    driver = data.get("driver")
    phone = data.get("phone")
    vehicle = data.get("vehicle")

    trip_id = str(uuid.uuid4())[:8]

    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO tracking_trips (trip_id, driver_name, phone, vehicle_number)
        VALUES (?, ?, ?, ?)
    """, (trip_id, driver, phone, vehicle))

    conn.commit()
    conn.close()

    full_link = f"/track/{trip_id}"

    return jsonify({"trip_id": trip_id, "link": full_link})

# ---------------------------
# Receive GPS from driver
# ---------------------------
@tracking_bp.post("/tracking/update")
def tracking_update():
    data = request.json

    trip_id = data.get("trip_id")
    lat = data.get("lat")
    lng = data.get("lng")

    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
        UPDATE tracking_trips
        SET last_lat = ?, last_lng = ?
        WHERE trip_id = ?
    """, (lat, lng, trip_id))

    conn.commit()
    conn.close()

    emit_gps_update(tracking_bp.socketio, {
        "trip_id": trip_id,
        "lat": lat,
        "lng": lng
    })

    return jsonify({"success": True})
