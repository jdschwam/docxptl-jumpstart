from pathlib import Path
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from services.render_docx import render_report

BASE_DIR = Path(__file__).resolve().parents[1]
app = FastAPI(title="AmerAz FastAPI Jumpstart")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "app" / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "message": None})

@app.post("/generate", response_class=HTMLResponse)
async def generate(
    request: Request,
    customer_name: str = Form(...),
    property_id: str = Form(...),
    property_name: str = Form(...),
    report_date: str = Form(...),
    street_address: str = Form(...),
    city: str = Form(...),
    state: str = Form(...),
    site_notes: str = Form(...),
    traffic_notes: str = Form(...),
    market_notes: str = Form(...),
    risk_notes: str = Form(...),
):
    context = {
        "customer_name": customer_name,
        "property_id": property_id,
        "property_name": property_name,
        "report_date": report_date,
        "street_address": street_address,
        "city": city,
        "state": state,
        "postal_code": "85701",
        "site_notes": site_notes,
        "traffic_notes": traffic_notes,
        "market_notes": market_notes,
        "risk_notes": risk_notes,
        "cover_logo_path": "assets/logos/sample-logo.png",
        "hero_image_path": "assets/images/sample-hero.png",
        "map_image_path": "assets/maps/sample-map.png",
    }
    try:
        out = render_report(BASE_DIR, context, f"{property_id}-test-report.docx")
        msg = f"Generated report: {out}"
    except Exception as e:
        msg = f"Generation failed: {e}"
    return templates.TemplateResponse("index.html", {"request": request, "message": msg})
