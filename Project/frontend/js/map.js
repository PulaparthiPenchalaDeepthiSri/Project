let map;
let markers = {};  

const socket = io("http://localhost:4000");

function initMap() {
    map = new google.maps.Map(document.getElementById("map"), {
        zoom: 13,
        center: { lat: 12.9716, lng: 77.5946 } // Default Bangalore
    });
}

socket.on("update_admin_map", data => {
    const { trip_id, lat, lon } = data;

    if (!markers[trip_id]) {
        markers[trip_id] = new google.maps.Marker({
            position: { lat, lng: lon },
            map,
            label: trip_id
        });
    } else {
        markers[trip_id].setPosition({ lat, lng: lon });
    }

    map.setCenter({ lat, lng: lon });
});

window.onload = initMap;
