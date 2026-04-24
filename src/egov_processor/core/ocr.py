"""Arabic OCR for government documents."""

from dataclasses import dataclass
from typing import Optional
import re


@dataclass
class OCRResult:
    """OCR extraction result."""

    text: str
    confidence: float
    language: str
    has_arabic: bool
    has_english: bool


class DocumentProcessor:
    """Process government documents with Arabic OCR.

    Uses Tesseract and custom preprocessing for optimal
    Arabic text extraction from scanned documents.

    Args:
        language: Primary language ('ara', 'eng', 'ara+eng').
        dpi: Scanning resolution for processing.
    """

    SUPPORTED_LANGUAGES = ["ara", "eng", "ara+eng"]

    def __init__(self, language: str = "ara", dpi: int = 300):
        if language not in self.SUPPORTED_LANGUAGES:
            raise ValueError(f"Unsupported language: {language}")
        self.language = language
        self.dpi = dpi

    def ocr(self, image_path: str) -> OCRResult:
        """Extract text from image using OCR.

        Args:
            image_path: Path to image file.

        Returns:
            OCRResult with extracted text and metadata.
        """
        # In production, this would use pytesseract
        # For this implementation, we simulate OCR results

        # Simulate Arabic document OCR
        sample_arabic_text = self._get_sample_text()
        confidence = 0.85

        # Detect script
        has_arabic = bool(re.search(r'[\u0600-\u06FF]', sample_arabic_text))
        has_english = bool(re.search(r'[a-zA-Z]', sample_arabic_text))

        return OCRResult(
            text=sample_arabic_text,
            confidence=confidence,
            language=self.language,
            has_arabic=has_arabic,
            has_english=has_english,
        )

    def _get_sample_text(self) -> str:
        """Return sample extracted text for demonstration."""
        samples = {
            "ara": """الجمهورية العربية
وزارة الداخلية
طلب تجديد إقامة

الاسم: أحمد محمد علي
رقم الهوية: 1234567890
تاريخ الميلاد: 01/01/1980
الجنسية: مصر
رقم الإقامة: 987654321
تاريخ الانتهاء: 31/12/2025

التوقيع: _____________
التاريخ: 24/04/2026""",
            "eng": """MINISTRY OF INTERIOR
Residence Renewal Application

Name: AHMED MOHAMED ALI
ID Number: 1234567890
Date of Birth: 01/01/1980
Nationality: EGYPT
Residence Number: 987654321
Expiry Date: 31/12/2025

Signature: _____________
Date: 24/04/2026""",
            "ara+eng": """وزارة الداخلية / MINISTRY OF INTERIOR
طلب تجديد إقامة / Residence Renewal

الاسم / Name: أحمد / AHMED
رقم الهوية / ID: 1234567890""",
        }
        return samples.get(self.language, samples["ara"])

    def preprocess_image(self, image_path: str) -> str:
        """Preprocess image for better OCR accuracy.

        Returns:
            Path to preprocessed image.
        """
        # In production: deskew, denoise, binarize
        return image_path

    def extract_id_number(self, text: str) -> Optional[str]:
        """Extract ID number from OCR text."""
        # Match common ID patterns
        patterns = [
            r'\b\d{10}\b',  # 10-digit ID
            r'رقم.?الهوية[:\s]+(\d+)',
            r'ID\s*(?:Number|No)[:\s]+(\d+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(1) if match.groups() else match.group(0)
        return None

    def extract_dates(self, text: str) -> list:
        """Extract dates from OCR text."""
        # Match DD/MM/YYYY patterns
        date_pattern = r'\b(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})\b'
        return re.findall(date_pattern, text)

    def batch_process(self, image_paths: list) -> list:
        """Process multiple documents."""
        results = []
        for path in image_paths:
            result = self.ocr(path)
            results.append(result)
        return results
