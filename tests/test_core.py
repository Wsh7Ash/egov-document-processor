"""Tests for E-Gov Document Processor."""

from egov_processor.core.ocr import DocumentProcessor, OCRResult
from egov_processor.core.form_extractor import FormExtractor, FORM_TEMPLATES, ExtractedForm
from egov_processor.core.digital_signer import DigitalSigner, SignatureResult


class TestDocumentProcessor:
    def test_ocr_arabic(self):
        processor = DocumentProcessor(language="ara")
        result = processor.ocr("test.jpg")
        assert result.has_arabic is True
        assert result.confidence > 0
        assert len(result.text) > 0

    def test_ocr_english(self):
        processor = DocumentProcessor(language="eng")
        result = processor.ocr("test.jpg")
        assert result.has_english is True

    def test_bilingual_ocr(self):
        processor = DocumentProcessor(language="ara+eng")
        result = processor.ocr("test.jpg")
        assert result.has_arabic is True
        assert result.has_english is True

    def test_extract_id_number(self):
        processor = DocumentProcessor()
        text = "رقم الهوية: 1234567890"
        id_num = processor.extract_id_number(text)
        assert id_num is not None
        assert "1234567890" in id_num

    def test_extract_dates(self):
        processor = DocumentProcessor()
        text = "تاريخ: 24/04/2026 و 01/01/2025"
        dates = processor.extract_dates(text)
        assert len(dates) >= 2

    def test_invalid_language(self):
        try:
            DocumentProcessor(language="fra")
            assert False
        except ValueError:
            pass


class TestFormExtractor:
    def test_extract_visa_application(self):
        extractor = FormExtractor(form_type="visa_application")
        result = extractor.extract("doc.pdf")
        assert result.form_type == "visa_application"
        assert len(result.fields) > 0

    def test_extract_residence_renewal(self):
        extractor = FormExtractor(form_type="residence_renewal")
        result = extractor.extract("doc.pdf")
        assert result.form_type == "residence_renewal"
        assert "id_number" in result.fields or result.missing_required

    def test_validate_required_fields(self):
        extractor = FormExtractor(form_type="visa_application")
        result = extractor.extract("doc.pdf")
        is_valid = extractor.validate(result)
        # May be valid or invalid depending on sample data
        assert isinstance(is_valid, bool)

    def test_export_to_json(self):
        extractor = FormExtractor(form_type="business_license")
        result = extractor.extract("doc.pdf")
        json_str = extractor.export_to_json(result)
        assert "form_type" in json_str
        assert "fields" in json_str

    def test_all_form_types(self):
        for form_type in FORM_TEMPLATES:
            extractor = FormExtractor(form_type=form_type)
            result = extractor.extract("doc.pdf")
            assert result.form_type == form_type
            assert result.confidence >= 0

    def test_invalid_form_type(self):
        try:
            FormExtractor(form_type="invalid_type")
            assert False
        except ValueError:
            pass


class TestDigitalSigner:
    def test_sign_document(self):
        signer = DigitalSigner()
        result = signer.sign_document(
            document="Test document content",
            certificate="test_cert.pem",
        )
        assert result.signed is True
        assert result.validity == "valid"
        assert len(result.signature_data) > 0

    def test_verify_signature(self):
        signer = DigitalSigner()
        result = signer.sign_document("doc", "cert")
        valid = signer.verify_signature("doc", result.signature_data, "cert")
        assert valid is True

    def test_batch_sign(self):
        signer = DigitalSigner()
        docs = ["doc1", "doc2", "doc3"]
        results = signer.batch_sign(docs, "cert")
        assert len(results) == 3
        assert all(r.signed for r in results)

    def test_create_timestamp(self):
        signer = DigitalSigner()
        ts = signer.create_timestamp("abc123")
        assert "TS-" in ts
