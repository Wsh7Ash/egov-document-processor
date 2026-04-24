"""Core modules for OCR, form extraction, and digital signatures."""

from egov_processor.core.ocr import DocumentProcessor
from egov_processor.core.form_extractor import FormExtractor
from egov_processor.core.digital_signer import DigitalSigner

__all__ = ["DocumentProcessor", "FormExtractor", "DigitalSigner"]
