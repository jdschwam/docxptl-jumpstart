from pathlib import Path
from docxtpl import DocxTemplate, InlineImage
from docx.shared import Mm


def render_report(base_dir: Path, context: dict, output_name: str) -> Path:
    template_path = base_dir / "docx_templates" / "location-analysis-template.docx"
    if not template_path.exists():
        raise FileNotFoundError(f"Template not found: {template_path}")

    doc = DocxTemplate(str(template_path))

    def maybe_image(rel_path: str, width_mm: int = 40):
        if not rel_path:
            return ""
        img_path = base_dir / rel_path
        if not img_path.exists():
            return ""
        return InlineImage(doc, str(img_path), width=Mm(width_mm))

    enriched = dict(context)
    enriched["logo_image"] = maybe_image(context.get("cover_logo_path", "assets/logos/sample-logo.png"), 30)
    enriched["hero_image"] = maybe_image(context.get("hero_image_path", "assets/images/sample-hero.png"), 120)
    enriched["map_image"] = maybe_image(context.get("map_image_path", "assets/maps/sample-map.png"), 120)
    enriched["chart_image"] = maybe_image("assets/charts/sample-chart.png", 120)

    enriched.setdefault("executive_summary", f"{context.get('property_name', 'Property')} appears well positioned for a first-pass location review.")
    enriched.setdefault("demographics_text", "Sample demographics narrative placeholder.")
    enriched.setdefault("competition_text", "Sample competition narrative placeholder.")
    enriched.setdefault("recommendations_text", "Sample recommendations narrative placeholder.")
    enriched.setdefault("summary_metric_1", context.get("summary_metric_1", "High Traffic"))
    enriched.setdefault("summary_metric_2", context.get("summary_metric_2", "Strong Visibility"))
    enriched.setdefault("summary_metric_3", context.get("summary_metric_3", "Near Growth Corridor"))
    enriched.setdefault("bullet_points", "- Strong access\n- Good frontage\n- Nearby growth")

    output_dir = base_dir / "output"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / output_name
    doc.render(enriched)
    doc.save(str(output_path))
    return output_path
