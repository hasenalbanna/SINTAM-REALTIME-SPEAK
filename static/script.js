document.addEventListener("DOMContentLoaded", () => {
    const statusText = document.getElementById("status-text");
    const pulse = document.querySelector(".pulse");
    const sinhalaBox = document.getElementById("sinhala-text");
    const tamilBox = document.getElementById("tamil-text");
    const visualizer = document.getElementById("visualizer");
    const errorToast = document.getElementById("error-toast");
    const colabBtn = document.getElementById("connect-colab");
    const colabInput = document.getElementById("colab-url");

    // Connect to FastAPI WebSocket
    const ws = new WebSocket(`ws://${window.location.host}/ws`);

    ws.onopen = () => {
        statusText.innerText = "Connected to Engine";
    };

    colabBtn.addEventListener("click", () => {
        const url = colabInput.value.trim();
        if (url && ws.readyState === WebSocket.OPEN) {
            ws.send(JSON.stringify({ type: "colab_url", url: url }));
            colabBtn.innerText = "Connected!";
            colabBtn.style.background = "var(--success)";
            setTimeout(() => { colabBtn.innerText = "Use Colab GPU"; colabBtn.style.background = ""; }, 2000);
        }
    });

    ws.onmessage = (event) => {
        const data = JSON.parse(event.data);

        if (data.type === "status") {
            statusText.innerText = data.text;
            
            if (data.text.includes("Listening")) {
                pulse.classList.add("listening");
                visualizer.classList.add("active");
            } else {
                pulse.classList.remove("listening");
                visualizer.classList.remove("active");
            }
        } 
        else if (data.type === "transcription") {
            sinhalaBox.innerText = data.text;
            sinhalaBox.classList.remove("placeholder");
            // Fade effect
            sinhalaBox.style.opacity = 0;
            setTimeout(() => sinhalaBox.style.opacity = 1, 50);
        }
        else if (data.type === "translation") {
            tamilBox.innerText = data.text;
            tamilBox.classList.remove("placeholder");
            tamilBox.style.opacity = 0;
            setTimeout(() => tamilBox.style.opacity = 1, 50);
        }
        else if (data.type === "error") {
            showError(data.text);
        }
    };

    ws.onclose = () => {
        statusText.innerText = "Disconnected. Refresh page.";
        pulse.style.backgroundColor = "#ef4444";
        pulse.style.boxShadow = "0 0 10px #ef4444";
        visualizer.classList.remove("active");
    };

    function showError(msg) {
        errorToast.innerText = msg;
        errorToast.classList.add("show");
        setTimeout(() => {
            errorToast.classList.remove("show");
        }, 3000);
    }
});
