"""FastAPI server for E-Gov Document Processor."""

from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel
from typing import Optional
import uvicorn


app = FastAPI(
    title="E-Gov Document Processor API",
    description="Arabic OCR, form extraction, and digital signatures for e-government",
    version="0.1.0",
    license_info={"name": "MIT"},
)


class OCRInput(BaseModel):
    language: str = "ara"


class FormExtractInput(BaseModel):
    form_type: str = "visa_application"


class SignInput(BaseModel):
    document_content: str
    certificate: str


@app.get("/health")
async def health():
    return {"status": "healthy", "version": "0.1.0"}


@app.post("/ocr")
async def ocr_document(input: OCRInput):
    from egov_processor.core.ocr import DocumentProcessor
    processor = DocumentProcessor(language=input.language)
    result = processor.ocr("placeholder.jpg")
    return {
        "text": result.text,
        "confidence": result.confidence,
        "has_arabic": result.has_arabic,
        "has_english": result.has_english,
    }


@app.post("/form/extract")
async def extract_form(input: FormExtractInput):
    from egov_processor.core.form_extractor import FormExtractor
    extractor = FormExtractor(form_type=input.form_type)
    result = extractor.extract("placeholder.pdf")
    return {
        "form_type": result.form_type,
        "fields": result.fields,
        "missing_required": result.missing_required,
        "confidence": result.confidence,
        "valid": extractor.validate(result),
    }


@app.post("/sign")
async def sign_document(input: SignInput):
    from egov_processor.core.digital_signer import DigitalSigner
    signer = DigitalSigner()
    result = signer.sign_document(input.document_content, input.certificate)
    return {
        "signed": result.signed,
        "signature": result.signature_data,
        "timestamp": result.timestamp,
        "validity": result.validity,
    }


@app.get("/form/types")
async def list_form_types():
    from egov_processor.core.form_extractor import FORM_TEMPLATES
    return {"form_types": list(FORM_TEMPLATES.keys())}


def main():
    uvicorn.run("egov_processor.api:app", host="0.0.0.0", port=8000, reload=True)


if __name__ == "__main__":
    main()
