
const API_URL = "http://127.0.0.1:8000";


// Helper: send a JSON request to backend
async function postJSON(endpoint, data) {

    const response = await fetch(`${API_URL}${endpoint}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(data)
    });

    const result = await response.json();

    if (!response.ok) {
        throw new Error(result.detail || "Request failed.");
    }

    return result;
}


// Helper: show loading and prevent duplicate submissions
async function handleRequest(button, output, requestFunction, successFunction) {

    button.disabled = true;
    const originalText = button.textContent;

    button.textContent = "Processing...";

    const isChat = output.classList.contains("chat-output");

    let loadingMessage = null;

    if (isChat) {
        loadingMessage = document.createElement("div");
        loadingMessage.className = "assistant-message";
        loadingMessage.textContent = "Thinking...";
        output.appendChild(loadingMessage);
    } else {
        output.textContent = "Please wait while AI processes your request...";
    }

    try {
        const result = await requestFunction();

        if (loadingMessage) {
            loadingMessage.remove();
        }

        successFunction(result);

    } catch (error) {

        if (loadingMessage) {
            loadingMessage.textContent = "Error: " + error.message;
        } else {
            output.textContent = "Error: " + error.message;
        }

    } finally {
        button.disabled = false;
        button.textContent = originalText;
    }
}

// 1. Lecture Summarizer

const summarizeBtn = document.getElementById("summarizeBtn");

if (summarizeBtn) {

    summarizeBtn.addEventListener("click", async () => {

        const text = document.getElementById("lectureText").value.trim();
        const output = document.getElementById("summaryOutput");

        if (!text) {
            output.textContent = "Please enter lecture content.";
            return;
        }

        await handleRequest(
            summarizeBtn,
            output,

            () => postJSON("/summarize", { text }),

            (result) => {
                output.textContent = result.summary;
            }
        );
    });
}


// 2. AI Tutor

const tutorBtn = document.getElementById("tutorBtn");

if (tutorBtn) {

    tutorBtn.addEventListener("click", async () => {

        const question = document.getElementById("tutorQuestion").value.trim();
        const output = document.getElementById("tutorOutput");

        if (!question) {
            alert("Please enter your question.");
            return;
        }

        const userMessage = document.createElement("div");
        userMessage.className = "user-message";
        userMessage.textContent = question;

        output.appendChild(userMessage);

        document.getElementById("tutorQuestion").value = "";

        await handleRequest(
            tutorBtn,
            output,

            () => postJSON("/tutor", { question }),

            (result) => {
                const message = document.createElement("div");
                message.className = "assistant-message";
                message.textContent = result.answer;

                output.appendChild(message);
                output.scrollTop = output.scrollHeight;
            }
        );
    });
}


// 3. Exam Generator

const examBtn = document.getElementById("examBtn");

if (examBtn) {

    examBtn.addEventListener("click", async () => {

        const text = document.getElementById("examText").value.trim();

        const number = Number(
            document.getElementById("questionCount").value
        );

        const difficulty = document.getElementById("difficulty").value;

        const output = document.getElementById("examOutput");

        if (!text) {
            output.textContent = "Please enter lecture material.";
            return;
        }

        if (!Number.isInteger(number) || number < 1 || number > 50) {
            output.textContent = "Enter a whole number between 1 and 50.";
            return;
        }

        await handleRequest(
            examBtn,
            output,

            () => postJSON("/generate-exam", {
                text: text,
                number_of_questions: number,
                difficulty: difficulty
            }),

            (result) => {
                output.textContent = result.exam;
            }
        );
    });
}


// 4. Document Upload

const uploadBtn = document.getElementById("uploadBtn");

if (uploadBtn) {

    uploadBtn.addEventListener("click", async () => {

        const fileInput = document.getElementById("documentFile");
        const status = document.getElementById("uploadStatus");

        if (!fileInput.files.length) {
            status.textContent = "Please select a document.";
            return;
        }

        const file = fileInput.files[0];

        const allowedExtensions = [".pdf", ".docx"];
        const extension = file.name.substring(file.name.lastIndexOf(".")).toLowerCase();

        if (!allowedExtensions.includes(extension)) {
            status.textContent = "Only PDF and DOCX files are supported.";
            return;
        }

        const formData = new FormData();
        formData.append("file", file);

        uploadBtn.disabled = true;
        uploadBtn.textContent = "Uploading...";
        status.textContent = "Processing document...";

        try {

            const response = await fetch(`${API_URL}/upload-document`, {
                method: "POST",
                body: formData
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.detail || "Upload failed.");
            }

            status.textContent =
                `${result.message}. Total chunks: ${result.number_of_chunks}`;

        } catch (error) {

            status.textContent = "Error: " + error.message;

        } finally {

            uploadBtn.disabled = false;
            uploadBtn.textContent = "Upload Document";
        }
    });
}


// 5. Document Question Answering

const documentQuestionBtn =
    document.getElementById("documentQuestionBtn");

if (documentQuestionBtn) {

    documentQuestionBtn.addEventListener("click", async () => {

        const question = document.getElementById("documentQuestion").value.trim();
        const output = document.getElementById("documentOutput");

        if (!question) {
            alert("Please enter a question.");
            return;
        }

        const userMessage = document.createElement("div");
        userMessage.className = "user-message";
        userMessage.textContent = question;

        output.appendChild(userMessage);

        document.getElementById("documentQuestion").value = "";

        await handleRequest(
            documentQuestionBtn,
            output,

            () => postJSON("/ask-question", { question }),

            (result) => {
                const message = document.createElement("div");
                message.className = "assistant-message";
                message.textContent = result.answer;

                output.appendChild(message);
                output.scrollTop = output.scrollHeight;
            }
        );
    });
}
