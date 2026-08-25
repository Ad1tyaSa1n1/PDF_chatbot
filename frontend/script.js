async function uploadPDF() {

    const fileInput = document.getElementById("pdf-file");

    const file = fileInput.files[0];

    if (!file) {
        alert("Please select a PDF first.");
        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    const status = document.getElementById("upload-status");
    status.textContent = "Uploading PDF...";

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/upload",
            {
                method: "POST",
                body: formData
            }
        );
        const data = await response.json();
        if (data.error) {

            status.textContent =
                "Error: " + data.error;

            return;
        }
        status.textContent =
            ` PDF uploaded! ${data.pages} pages, ${data.chunks} chunks.`;
        addMessage(
            "PDF uploaded successfully! You can now ask questions.",
            "bot"
        );

    }

    catch (error) {
        console.error(error);
        status.textContent =
            " Upload failed.";
    }
}

async function askQuestion() {

    const input = document.getElementById("question");

    const question = input.value.trim();

    if (question === "") {
        return;
    }

    addMessage(question, "user");

    input.value = "";

    addMessage("Thinking...", "bot");

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/ask",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    question: question
                })
            }
        );

        const data = await response.json();
        const chatBox =
            document.getElementById("chat-box");
        chatBox.removeChild(
            chatBox.lastElementChild
        );

        if (data.error) {
            addMessage(
                "Error: " + data.error,
                "bot"
            );

            return;
        }

        addMessage(
            data.answer,
            "bot"
        );

    }
    catch (error) {

        console.error(error);

        const chatBox =
            document.getElementById("chat-box");

        chatBox.removeChild(
            chatBox.lastElementChild
        );

        addMessage(
            "Sorry, something went wrong.",
            "bot"
        );
    }
}

function addMessage(text, type) {

    const chatBox =
        document.getElementById("chat-box");

    const message =
        document.createElement("div");

    message.classList.add("message");

    message.classList.add(type);

    message.textContent = text;

    chatBox.appendChild(message);

    chatBox.scrollTop =
        chatBox.scrollHeight;
}