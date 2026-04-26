const video = document.getElementById("video");
const textOutput = document.getElementById("text");
const statusOutput = document.getElementById("status");
const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");
const scanner = document.getElementById("scanner");
const historyList = document.getElementById("history");
const speakBtn = document.getElementById("speakBtn");
const themeToggle = document.getElementById("themeToggle");

let history = [];
let captureInterval = null;

async function startCamera() {
    const stream = await navigator.mediaDevices.getUserMedia({ video: true });
    video.srcObject = stream;
}

async function sendFrame() {

    if (video.videoWidth === 0 || video.videoHeight === 0) return;

    const canvas = document.createElement("canvas");
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const ctx = canvas.getContext("2d");
    ctx.drawImage(video, 0, 0);

    const imageData = canvas.toDataURL("image/jpeg");

    try {
        const response = await fetch("http://localhost:5000/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ image: imageData })
        });

        const data = await response.json();

        // ⭐ CLEAN OUTPUT (No Landmarks)
        if (data.confidence !== undefined) {
            textOutput.innerText = `${data.result} (${data.confidence}%)`;
        } else {
            textOutput.innerText = data.result;
        }

        // ⭐ HISTORY UPDATE
        if (data.result !== "No Hand" && data.result !== "Backend Error") {

            history.unshift(data.result);

            if (history.length > 5) history.pop();

            historyList.innerHTML = "";

            history.forEach(item => {
                const li = document.createElement("li");
                li.innerText = item;
                historyList.appendChild(li);
            });
        }

    } catch (err) {
        console.error(err);
        textOutput.innerText = "ERROR";
    }
}

startBtn.onclick = () => {

    statusOutput.innerText = "Capturing";
    statusOutput.className = "status active";

    scanner.classList.remove("hidden");

    startBtn.disabled = true;
    stopBtn.disabled = false;

    captureInterval = setInterval(sendFrame, 1000);
};

stopBtn.onclick = () => {

    statusOutput.innerText = "Stopped";
    statusOutput.className = "status idle";

    scanner.classList.add("hidden");

    startBtn.disabled = false;
    stopBtn.disabled = true;

    clearInterval(captureInterval);
};

startCamera();

speakBtn.onclick = () => {

    const text = textOutput.innerText;

    if (!text || text === "---") return;

    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-US";

    window.speechSynthesis.speak(speech);
};

themeToggle.onclick = () => {

    document.body.classList.toggle("dark");

    if (document.body.classList.contains("dark")) {
        themeToggle.innerText = "☀️ Light Mode";
    } else {
        themeToggle.innerText = "🌙 Dark Mode";
    }
};