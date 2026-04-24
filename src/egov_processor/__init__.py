"""Open E-Gov Document Processor."""

__version__ = "0.1.0"

from egov_processor.core.ocr import DocumentProcessor
from egov_processor.core.form_extractor import FormExtractor
from egov_processor.core.digital_signer import DigitalSigner

__all__ = ["DocumentProcessor", "FormExtractor", "DigitalSigner"]
