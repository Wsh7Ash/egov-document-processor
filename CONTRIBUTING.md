# Contributing to Open E-Gov Document Processor

We welcome contributions! Priority areas: OCR accuracy improvements, new form templates, PKI integration.

## Development Setup
```bash
git clone https://github.com/Wsh7Ash/egov-document-processor.git
cd egov-document-processor
pip install -e ".[dev,ocr]"
pytest
```

## Adding a Form Template
1. Add to `core/form_extractor.py` FORM_TEMPLATES
2. Define fields and required fields
3. Add Arabic field names mapping
4. Add tests
5. Update README

## Code of Conduct
Be respectful, inclusive, and constructive.
