const socket = io("http://localhost:4000");

const urlParams = new URLSearchParams(window.location.search);
const trip_id = urlParams.get("id");

function sendLocation() {
    if (!navigator.geolocation) return;

    navigator.geolocation.getCurrentPosition(pos => {
        socket.emit("send_location", {
            trip_id,
            lat: pos.coords.latitude,
            lon: pos.coords.longitude
        });
    });
}

setInterval(sendLocation, 3000);
