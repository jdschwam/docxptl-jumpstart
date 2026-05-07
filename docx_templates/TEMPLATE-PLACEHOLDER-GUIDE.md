# DOCX Template Placeholder Guide

Create a Word document named `location-analysis-template.docx` in this folder.

Use Word to lay out a sample branded report and place these placeholders where content should be injected.

## Basic text placeholders
- `{{ customer_name }}`
- `{{ property_id }}`
- `{{ property_name }}`
- `{{ street_address }}`
- `{{ city }}`
- `{{ state }}`
- `{{ postal_code }}`
- `{{ report_date }}`
- `{{ analyst_name }}`

## Narrative placeholders
- `{{ executive_summary }}`
- `{{ demographics_text }}`
- `{{ competition_text }}`
- `{{ recommendations_text }}`

## List placeholders
- `{{ bullet_points }}` (or reserve a section where rendered text can contain bullets)

## Image placeholders
- `{{ logo_image }}`
- `{{ hero_image }}`
- `{{ map_image }}`
- `{{ chart_image }}`

## Table-related placeholders
Use a normal Word table and reserve text cells for:
- `{{ summary_metric_1 }}`
- `{{ summary_metric_2 }}`
- `{{ summary_metric_3 }}`

## Optional sections
For a first manual test, include headings for these sections and simply allow their body text to be blank if disabled:
- Executive Summary
- Demographics
- Competition
- Recommendations

## Structural ideas to test
- Cover page with logo and hero image.
- Header/footer with page number and customer name.
- Summary table.
- Bulleted highlights section.
- One map graphic.
- One chart image.
- Optional appendix section.

## Important limitation
`docxtpl` works best when placeholders are kept simple and not split across multiple Word runs; build and test the template incrementally.[web:77][web:104]
