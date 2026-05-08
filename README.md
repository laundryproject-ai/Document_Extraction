# Intelligent Document Extraction Platform

## Overview
This project is a Python-based Intelligent Document Extraction Platform that scans uploaded documents, extracts important information using OCR, and displays structured output.

The platform supports:
- Aadhaar Card
- Driving Licence
- Passport
- Invoice

---

## Features
- OCR-based text extraction using Tesseract OCR
- Template-based extraction
- Multiple document type support
- FastAPI backend
- Streamlit frontend UI
- SQLite database integration
- SQLAlchemy ORM
- Logging using Loguru
- Pydantic validation
- Exception handling

---

## Tech Stack

| Layer | Technology |
|-------|-------------|
| Backend API | FastAPI |
| OCR | Tesseract OCR |
| UI | Streamlit |
| Database | SQLite |
| ORM | SQLAlchemy |
| Logging | Loguru |
| Validation | Pydantic |

---

## Project Structure

```bash
DOCUMENT_EXTRACTION/
│
├── backend/
│   ├── api/
│   ├── services/
│   ├── db/
│   ├── core/
│   ├── schemas/
│   └── templates/
│
├── frontend/
├── uploads/
├── tests/
└── venv/
```

---

## Installation

### Clone Repository
```bash
git clone https://github.com/laundryproject-ai/Document_Extraction.git
```

### Create Virtual Environment
```bash
python -m venv venv
```

### Activate Virtual Environment
```bash
venv\Scripts\activate
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

---

## Run Backend

```bash
python -m uvicorn backend.main:app --reload
```

Backend runs on:
```txt
http://127.0.0.1:8000
```

---

## Run Frontend

```bash
python -m streamlit run frontend/app.py
```

Frontend runs on:
```txt
http://localhost:8501
```

---

## OCR Setup

Install Tesseract OCR:

https://github.com/UB-Mannheim/tesseract/wiki

Update Tesseract path inside:
```txt
backend/services/ocr_service.py
```

Example:
```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

---

## Future Improvements
- OpenAI LLM integration
- PostgreSQL support
- Docker deployment
- Authentication system
- PDF document support

---

## Author
Suhani Upase