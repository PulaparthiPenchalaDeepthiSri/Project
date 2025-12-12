def emit_gps_update(socketio, data):
    if socketio:
        socketio.emit("gps_update", data, namespace="/live")
        print("WS → gps_update:", data)
