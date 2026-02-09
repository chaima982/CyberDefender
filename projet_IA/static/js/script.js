document.getElementById("attackForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const resultDiv = document.getElementById("result");

    const data = {
        duration: parseFloat(document.getElementById("duration").value),
        src_bytes: parseFloat(document.getElementById("src_bytes").value),
        dst_bytes: parseFloat(document.getElementById("dst_bytes").value),
        spkts: parseFloat(document.getElementById("spkts").value),
        dpkts: parseFloat(document.getElementById("dpkts").value)
    };

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (result.error) {
            resultDiv.innerHTML = "⚠️ <b>Erreur :</b> " + result.error;
        } else {
            resultDiv.innerHTML = "🛑 <b>Type d'attaque :</b> " + result.attack_type;
        }

    } catch (error) {
        resultDiv.innerHTML = "⚠️ Erreur de connexion au serveur Flask";
    }
});
