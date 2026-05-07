# AmerAz Jumpstart Prototype

This is a minimal FastAPI + DOCX templating prototype to test the report-generation process discussed for AmerAz: AI Report Automation Platform.

## What this prototype includes
- FastAPI local web UI.
- Sample prompt file.
- Sample run/config YAML.
- Sample property CSV.
- DOCX template specification and placeholder guide.
- Python render logic using `docxtpl` as the primary DOCX engine.
- Optional markdown export.
- Zsh script to scaffold the folder structure from scratch.
- Sample assets and generated chart image placeholders.

## What you need to do first
1. Create a real Word template in `docx_templates/location-analysis-template.docx` using the placeholder guide in `docx_templates/TEMPLATE-PLACEHOLDER-GUIDE.md`.
2. Install dependencies from `requirements.txt`.
3. Run the app locally.

## Quick start
```bash
cd ameraz-jumpstart
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open `http://127.0.0.1:8000` in your browser.

## Notes
- DOCX generation uses `docxtpl`, which supports placeholders, inline images, and subdocuments.[web:77][web:107]
- FastAPI supports template rendering and form/file handling for a simple local web interface.[web:7][web:153]
- Pandoc is included only as an optional secondary export path for markdown conversion workflows.[web:41][web:163]
