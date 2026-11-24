
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
import tempfile
import os

from modules.summarizer import summarize_text
from modules.ai_tutor import tutor_question
from modules.exam_generator import generate_exam
from modules.question_answer import answer_question

from rag.document_processor import extract_text
from rag.chunking import split_into_chunks
from rag.embeddings import generate_embeddings
from rag.retrieval import retrieve_relevant_chunks



app = FastAPI(
    title="Student AI Assistant",
    description="AI-powered academic assistance system",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


document_chunks = []
document_embeddings = None


class TextRequest(BaseModel):
    text: str


class TutorRequest(BaseModel):
    question: str


class ExamRequest(BaseModel):
    text: str
    number_of_questions: int = 10
    difficulty: str = "medium"


class QuestionRequest(BaseModel):
    question: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Student AI Assistant Backend is running"
    }


# Lecture summarizer
@app.post("/summarize")
def summarize(request: TextRequest):

    try:
        result = summarize_text(request.text)

        return {"summary": result}

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


# AI tutor
@app.post("/tutor")
def tutor(request: TutorRequest):

    try:
        result = tutor_question(request.question)

        return {"answer": result}

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


# Exam question generator
@app.post("/generate-exam")
def exam(request: ExamRequest):

    try:
        result = generate_exam(
            request.text,
            request.number_of_questions,
            request.difficulty
        )

        return {"exam": result}

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


# Upload a document for RAG
@app.post("/upload-document")
async def upload_document(file: UploadFile = File(...)):

    global document_chunks, document_embeddings

    extension = Path(file.filename or "").suffix.lower()

    if extension not in [".pdf", ".docx"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are supported."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=extension,
            delete=False
        ) as temporary_file:

            temporary_file.write(content)
            temporary_path = temporary_file.name

        text = extract_text(temporary_path)

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in document."
            )

        chunks = split_into_chunks(text)

        embeddings = generate_embeddings(chunks)

        document_chunks = chunks
        document_embeddings = embeddings

        return {
            "message": "Document uploaded and processed successfully",
            "number_of_chunks": len(chunks)
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

    finally:
        if temporary_path and os.path.exists(temporary_path):
            os.remove(temporary_path)


# Document-based question answering
@app.post("/ask-question")
def ask_question(request: QuestionRequest):

    if not document_chunks or document_embeddings is None:
        raise HTTPException(
            status_code=400,
            detail="Please upload a document first."
        )

    try:
        relevant_chunks = retrieve_relevant_chunks(
            request.question,
            document_chunks,
            document_embeddings,
            top_k=3
        )

        context = "\n\n".join(relevant_chunks)

        result = answer_question(
            request.question,
            context
        )

        return {
            "question": request.question,
            "answer": result,
            "retrieved_chunks": len(relevant_chunks)
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
