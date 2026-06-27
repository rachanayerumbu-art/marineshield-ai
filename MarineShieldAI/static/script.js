// =========================
// VOICE ALERT (TEXT TO SPEECH)
// =========================
function voiceAlert() {

    let language = document.getElementById("language").value;

    let message = "High waves detected. Return to shore immediately.";

    if (language === "kn-IN")
        message = "ಎತ್ತರದ ಅಲೆಗಳು ಕಂಡುಬಂದಿವೆ. ತೀರಕ್ಕೆ ಹಿಂತಿರುಗಿ.";

    if (language === "hi-IN")
        message = "ऊँची लहरें पाई गई हैं। कृपया किनारे लौट जाएँ।";

    if (language === "ta-IN")
        message = "உயரமான அலைகள் கண்டறியப்பட்டுள்ளன. கரைக்கு திரும்புங்கள்.";

    if (language === "te-IN")
        message = "ఎత్తైన అలలు గుర్తించబడ్డాయి. దయచేసి ఒడ్డుకు తిరిగి వెళ్లండి.";

    let speech = new SpeechSynthesisUtterance(message);
    speech.lang = language;
    speech.rate = 1;

    window.speechSynthesis.speak(speech);
}


// =========================
// VOICE DETECTION (FIXED)
// =========================
function startListening() {

    let output = document.getElementById("voiceOutput");

    if (!('webkitSpeechRecognition' in window)) {
        output.innerText = "Speech Recognition not supported.";
        return;
    }

    let recognition = new webkitSpeechRecognition();
    recognition.lang = "en-IN";
    recognition.start();

    output.innerText = "Listening... 🎤";

    recognition.onresult = function(event) {
        let text = event.results[0][0].transcript;
        output.innerText = "You said: " + text;

        if (text.toLowerCase().includes("sos")) {
            window.location.href = "/sos";
        }
    };

    recognition.onerror = function() {
        output.innerText = "Voice error. Try again.";
    };
}


// =========================
// SOS BUTTON (FULL FIX)
// =========================
document.addEventListener("DOMContentLoaded", function () {

    const button = document.getElementById("sosButton");
    const messageBox = document.getElementById("message");

    if (!button) return;

    button.addEventListener("click", function () {

        messageBox.innerText = "Sending SOS... 🚨";

        fetch("/sendSOS", {
            method: "POST"
        })
        .then(res => res.json())
        .then(data => {
            messageBox.innerText = data.message;
        })
        .catch(err => {
            messageBox.innerText = "SOS failed. Server error.";
        });

    });

});