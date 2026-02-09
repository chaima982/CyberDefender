document.getElementById("attackForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const resultDiv = document.getElementById("result");

    const data = {
        dur: document.getElementById("dur").value,
        sbytes: document.getElementById("sbytes").value,
        dbytes: document.getElementById("dbytes").value,
        sttl: document.getElementById("sttl").value,
        dttl: document.getElementById("dttl").value
    };

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        resultDiv.style.display = "block";

        if (result.error) {
            resultDiv.innerHTML = "⚠️ Error: " + result.error;
        } else {
            resultDiv.innerHTML =
                "🚨 <b>Detected Attack Type:</b><br><span>" +
                result.attack_type +
                "</span>";
        }

    } catch (error) {
        resultDiv.style.display = "block";
        resultDiv.innerHTML = "⚠️ Flask server not reachable";
    }
});
