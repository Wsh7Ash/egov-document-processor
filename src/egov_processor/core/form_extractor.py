"""Form data extraction for government documents."""

from dataclasses import dataclass, field
from typing import Dict, Optional


# Form templates for different document types
FORM_TEMPLATES = {
    "visa_application": {
        "fields": ["name", "nationality", "passport_number", "date_of_birth", "purpose"],
        "required": ["name", "passport_number"],
    },
    "residence_renewal": {
        "fields": ["name", "id_number", "residence_number", "expiry_date", "employer"],
        "required": ["name", "id_number", "residence_number"],
    },
    "business_license": {
        "fields": ["company_name", "license_number", "owner_name", "activity_type", "address"],
        "required": ["company_name", "license_number"],
    },
    "vehicle_registration": {
        "fields": ["plate_number", "owner_name", "vehicle_type", "model_year", "chassis_number"],
        "required": ["plate_number", "owner_name"],
    },
    "birth_certificate": {
        "fields": ["child_name", "father_name", "mother_name", "birth_date", "birth_place"],
        "required": ["child_name", "father_name", "birth_date"],
    },
}


@dataclass
class ExtractedForm:
    """Extracted form data."""

    form_type: str
    fields: Dict[str, str] = field(default_factory=dict)
    missing_required: list = field(default_factory=list)
    confidence: float = 0.0


class FormExtractor:
    """Extract structured data from filled forms.

    Uses OCR and field detection to extract information
    from government form documents.

    Args:
        form_type: Type of form being processed.
    """

    def __init__(self, form_type: str = "visa_application"):
        if form_type not in FORM_TEMPLATES:
            raise ValueError(f"Unknown form type: {form_type}. Available: {list(FORM_TEMPLATES.keys())}")
        self.form_type = form_type
        self.template = FORM_TEMPLATES[form_type]

    def extract(self, document_path: str) -> ExtractedForm:
        """Extract form fields from document.

        Args:
            document_path: Path to form document.

        Returns:
            ExtractedForm with field values.
        """
        # In production: OCR + field detection
        # For demo: return simulated data

        sample_data = self._get_sample_data()

        # Check for missing required fields
        missing = [f for f in self.template["required"] if not sample_data.get(f)]

        # Calculate confidence based on field completeness
        total_fields = len(self.template["fields"])
        filled_fields = len([f for f in sample_data if sample_data[f]])
        confidence = filled_fields / total_fields

        return ExtractedForm(
            form_type=self.form_type,
            fields=sample_data,
            missing_required=missing,
            confidence=round(confidence, 2),
        )

    def _get_sample_data(self) -> Dict[str, str]:
        """Get sample extracted data for demonstration."""
        samples = {
            "visa_application": {
                "name": "أحمد محمد علي / AHMED MOHAMED ALI",
                "nationality": "مصر / EGYPT",
                "passport_number": "A12345678",
                "date_of_birth": "01/01/1980",
                "purpose": "عمل / WORK",
            },
            "residence_renewal": {
                "name": "خالد عبدالله السالم",
                "id_number": "1234567890",
                "residence_number": "987654321",
                "expiry_date": "31/12/2025",
                "employer": "شركة التقنية المتقدمة",
            },
            "business_license": {
                "company_name": "مؤسسة النجاح التجارية",
                "license_number": "TR-2024-5678",
                "owner_name": "محمد أحمد",
                "activity_type": "استيراد وتصدير",
                "address": "الرياض - حي العليا",
            },
            "vehicle_registration": {
                "plate_number": "أ ب ت 1234",
                "owner_name": "سالم عبدالرحمن",
                "vehicle_type": "سيارة خاصة",
                "model_year": "2023",
                "chassis_number": "WBA12345678901234",
            },
            "birth_certificate": {
                "child_name": "فاطمة أحمد",
                "father_name": "أحمد محمد",
                "mother_name": "سارة علي",
                "birth_date": "15/03/2024",
                "birth_place": "الرياض",
            },
        }
        return samples.get(self.form_type, {})

    def validate(self, extracted: ExtractedForm) -> bool:
        """Validate extracted form data.

        Returns:
            True if all required fields present.
        """
        return len(extracted.missing_required) == 0

    def get_field_mapping(self) -> Dict[str, str]:
        """Get field name mappings (Arabic to English)."""
        mappings = {
            "visa_application": {
                "name": "الاسم الكامل",
                "nationality": "الجنسية",
                "passport_number": "رقم جواز السفر",
                "date_of_birth": "تاريخ الميلاد",
                "purpose": "الغرض من الزيارة",
            },
            "residence_renewal": {
                "name": "الاسم",
                "id_number": "رقم الهوية",
                "residence_number": "رقم الإقامة",
                "expiry_date": "تاريخ الانتهاء",
                "employer": "جهة العمل",
            },
        }
        return mappings.get(self.form_type, {})

    def export_to_json(self, extracted: ExtractedForm) -> str:
        """Export extracted data to JSON format."""
        import json
        return json.dumps({
            "form_type": extracted.form_type,
            "fields": extracted.fields,
            "missing_required": extracted.missing_required,
            "confidence": extracted.confidence,
        }, ensure_ascii=False, indent=2)
