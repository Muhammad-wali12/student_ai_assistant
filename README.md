# Student AI Assistant

Student AI Assistant is a full-stack academic assistance application with a FastAPI backend and a browser-based frontend. It uses the Groq API for AI-generated responses and a local sentence-transformer model for document retrieval.

## Features

- **Lecture Summarizer** - Converts lecture notes into an organized summary containing the main topic, key concepts, definitions, important points, and conclusion.
- **AI Tutor** - Answers academic questions with simple explanations, examples, and step-by-step guidance.
- **Exam Generator** - Creates 1-50 practice questions at an easy, medium, or hard difficulty level. The generated exam includes an answer key.
- **Document Q&A** - Uploads PDF or DOCX study material, splits it into overlapping chunks, creates embeddings, retrieves relevant sections, and answers questions from those sections.
- **Responsive Web Interface** - Provides a dashboard and dedicated pages for every learning tool.

## Technology Stack

### Frontend

- HTML5
- CSS3
- Vanilla JavaScript
- Fetch API
- Live Server or another static web server

### Backend

- Python 3
- FastAPI
- Uvicorn
- Groq API
- Pydantic
- PyMuPDF for PDF text extraction
- python-docx for DOCX text extraction
- sentence-transformers with `all-MiniLM-L6-v2`
- NumPy

## Project Structure

```text
student_ai_assistant/
|-- README.md
|-- Student AI assistant.docx
|-- Backend/
|   |-- main.py                 # FastAPI application and API routes
|   |-- config.py               # Environment configuration
|   |-- llm_service.py          # Groq API client and response generation
|   |-- requirements.txt        # Python dependencies
|   |-- test.py                 # Standalone Groq API smoke test
|   |-- modules/
|   |   |-- ai_tutor.py
|   |   |-- exam_generator.py
|   |   |-- question_answer.py
|   |   `-- summarizer.py
|   `-- rag/
|       |-- document_processor.py
|       |-- chunking.py
|       |-- embeddings.py
|       `-- retrieval.py
`-- Frontend/
    |-- index.html
    |-- css/style.css
    |-- js/script.js
    `-- Pages/
        |-- tutor.html
        |-- summarizer.html
        |-- exam.html
        `-- question_answer.html
```

## Prerequisites

- Python 3.10 or later
- A Groq API key
- Internet access for Groq API requests and the first download of the `all-MiniLM-L6-v2` embedding model
- A modern web browser
- Live Server or another static HTTP server for the frontend

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/Muhammad-wali12/student_ai_assistant.git
cd student_ai_assistant
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, allow it for the current process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 3. Install backend dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r Backend\requirements.txt
```

### 4. Configure the Groq API key

Create a `.env` file in the `Backend` directory:

```text
GROQ_API_KEY=your_groq_api_key_here
```

`config.py` loads this value with `python-dotenv`. Do not commit `.env` or expose the API key in frontend code.

## Running the Application

### Start the backend

From the project root:

```powershell
cd Backend
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Verify it is running:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

### Start the frontend

Open the `Frontend` folder in VS Code, start Live Server, and open `Frontend/index.html`.

The default Live Server URLs (`http://127.0.0.1:5500` and `http://localhost:5500`) are allowed by the backend CORS configuration. To use another origin, update the `allow_origins` list in `Backend/main.py`.

## Using the Application

### Lecture Summarizer

1. Open **Lecture Summarizer**.
2. Paste lecture notes into the text area.
3. Select **Generate Summary**.
4. Review the generated summary in the output panel.

### AI Tutor

1. Open **AI Tutor**.
2. Enter an academic question.
3. Select **Ask AI**.
4. Continue asking questions in the chat-style interface.

### Exam Generator

1. Open **Exam Generator**.
2. Paste lecture material.
3. Enter a question count from 1 to 50.
4. Select `easy`, `medium`, or `hard`.
5. Select **Generate Exam**.

The request is limited to the supplied lecture material, and the prompt asks the model to include a separate answer key.

### Document Q&A

1. Open **Document Q&A**.
2. Choose a PDF or DOCX file.
3. Select **Upload Document**.
4. Wait until the document is chunked and embedded.
5. Enter a question and select **Ask Question**.

The backend keeps uploaded document chunks and embeddings in process memory. Uploading another document replaces the previous document. Restarting or stopping the backend clears this state.

## REST API

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Health/status message |
| `POST` | `/summarize` | Summarize lecture text |
| `POST` | `/tutor` | Ask a general academic question |
| `POST` | `/generate-exam` | Generate practice questions and an answer key |
| `POST` | `/upload-document` | Upload and process a PDF or DOCX document |
| `POST` | `/ask-question` | Ask a question about the uploaded document |

### Request examples

Summarize text:

```json
POST /summarize

{
  "text": "Photosynthesis is the process..."
}
```

Ask the tutor:

```json
POST /tutor

{
  "question": "Explain the difference between RAM and ROM."
}
```

Generate an exam:

```json
POST /generate-exam

{
  "text": "An operating system manages hardware and software resources.",
  "number_of_questions": 10,
  "difficulty": "medium"
}
```

Ask about the uploaded document:

```json
POST /ask-question

{
  "question": "What are the main conclusions?"
}
```

Upload a document from PowerShell:

```powershell
$form = @{ file = Get-Item ".\study-material.pdf" }
Invoke-RestMethod -Uri "http://127.0.0.1:8000/upload-document" -Method Post -Form $form
```

## How Document RAG Works

1. PDF text is extracted with PyMuPDF or DOCX text is extracted with python-docx.
2. Text is split into chunks of 500 words with a 100-word overlap.
3. Each chunk is converted into a normalized vector with `all-MiniLM-L6-v2`.
4. The question is embedded with the same model.
5. NumPy calculates dot-product similarity and returns the three closest chunks.
6. The Groq model answers using only those retrieved chunks.

This retrieval design keeps the application local for embeddings and uses Groq for final response generation.

## Configuration Reference

| Name | Location | Required | Description |
|---|---|---|---|
| `GROQ_API_KEY` | `Backend/.env` | Yes | Authentication key for the Groq API |
| `API_URL` | `Frontend/js/script.js` | Yes | Backend URL; defaults to `http://127.0.0.1:8000` |

The LLM service currently uses the `openai/gpt-oss-120b` Groq model and a 30-second timeout with one retry.

## Testing

This repository does not currently include an automated pytest suite. `Backend/test.py` is a standalone Groq connectivity and response-generation check:

```powershell
cd Backend
python test.py
```

Before running this script, ensure `GROQ_API_KEY` is configured in `Backend/.env`.

## Troubleshooting

### `GROQ_API_KEY` is missing or invalid

- Confirm that `.env` is inside the `Backend` directory.
- Confirm that `.env` contains `GROQ_API_KEY=...`.
- Restart Uvicorn after changing environment variables.
- Start the backend from the `Backend` directory.

### Frontend cannot connect to the backend

- Start Uvicorn on port `8000`.
- Open the frontend with Live Server or another web server.
- Confirm that `API_URL` in `Frontend/js/script.js` matches the backend address.
- If using a non-default frontend origin, add it to `allow_origins` in `Backend/main.py`.

### Document upload fails

- Use a PDF or DOCX file.
- Confirm that the file is not empty.
- Confirm that a PDF contains extractable text; image-only scanned PDFs are not OCR-enabled.
- Restart the backend if its process state is no longer valid.

### The embedding model downloads slowly or fails

- The `all-MiniLM-L6-v2` model is downloaded when the embedding module or document upload is first used.
- Ensure the machine has internet access and enough free disk space.
- Re-run the upload after the download completes.

### Import errors

- Activate the virtual environment.
- Reinstall dependencies:

```powershell
python -m pip install -r Backend\requirements.txt
```

## Limitations

- Document chunks and embeddings are stored only in memory, not in a database or persistent vector store.
- A backend restart clears the currently uploaded document.
- The app does not provide authentication or per-user document isolation.
- Scanned PDFs do not have OCR enabled.
- AI responses may contain mistakes and should be checked against academic sources.
- Internet access and Groq API availability are required for generated responses.