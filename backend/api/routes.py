import os
import json
from fastapi import APIRouter, UploadFile, File, Form
from backend.services.ocr_service import OCRService
from backend.services.llm_service import LLMService
from backend.db.database import SessionLocal, engine
from backend.db.models import Base, Document
from backend.core.logger import logger

router = APIRouter()
Base.metadata.create_all(bind=engine)

ocr_service = OCRService()
llm_service = LLMService()

@router.post("/extract")
async def extract_document(
    document_type: str = Form(...),
    file: UploadFile = File(...)
):
    try:
        os.makedirs("uploads", exist_ok=True)

        file_path = f"uploads/{file.filename}"
        with open(file_path, "wb") as f:
            f.write(await file.read())

        logger.info(f"File uploaded: {file.filename}")

        template_path = f"backend/templates/{document_type}.json"
        with open(template_path, "r") as f:
            template = json.load(f)

        text = ocr_service.extract_text(file_path)
        extracted_data = llm_service.extract_data(text, template)

        db = SessionLocal()
        doc = Document(
            document_type=document_type,
            extracted_data=json.dumps(extracted_data)
        )
        db.add(doc)
        db.commit()
        db.close()

        logger.info("Extraction completed successfully")

        return {
            "status": "success",
            "document_type": document_type,
            "extracted_data": extracted_data
        }

    except Exception as e:
        logger.error(str(e))
        return {"status": "error", "message": str(e)}