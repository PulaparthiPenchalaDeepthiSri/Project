document.getElementById("generateLinkBtn").onclick = async () => {
    const driver = driverName.value;
    const phone = driverPhone.value;
    const vehicle = vehicleNo.value;

    const res = await fetch("/api/tracking/create", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ driver, phone, vehicle })
    });

    const data = await res.json();

    trackingLink.value = data.link;
    generatedLinkBox.classList.remove("hidden");
};

function copyTrackingLink() {
    navigator.clipboard.writeText(trackingLink.value);
    alert("Copied!");
}
