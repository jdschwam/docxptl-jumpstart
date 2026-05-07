# Sample Word Template Content Layout

Use this as a rough content outline when building `location-analysis-template.docx` in Microsoft Word.

## Cover page
- `{{ logo_image }}`
- Report title: Location Analysis Report
- Customer: `{{ customer_name }}`
- Property: `{{ property_name }}`
- Date: `{{ report_date }}`
- `{{ hero_image }}`

## Header/footer
- Header text: `{{ customer_name }}`
- Footer text: `{{ property_id }}` and Word page number field

## Section 1: Property snapshot
- Property ID: `{{ property_id }}`
- Address: `{{ street_address }}, {{ city }}, {{ state }} {{ postal_code }}`
- Analyst: `{{ analyst_name }}`

## Section 2: Executive Summary
- `{{ executive_summary }}`

## Section 3: Highlights
- Insert a bulleted list area tied to `{{ bullet_points }}` or manually map bullets from generated text.

## Section 4: Summary Table
Create a 2-column or 3-column table with cells for:
- `{{ summary_metric_1 }}`
- `{{ summary_metric_2 }}`
- `{{ summary_metric_3 }}`

## Section 5: Demographics
- `{{ demographics_text }}`

## Section 6: Competition
- `{{ competition_text }}`

## Section 7: Recommendations
- `{{ recommendations_text }}`

## Section 8: Graphics and charts
- `{{ map_image }}`
- `{{ chart_image }}`

## Section 9: Appendix / site notes
- Site notes: `{{ site_notes }}`
- Traffic notes: `{{ traffic_notes }}`
- Market notes: `{{ market_notes }}`
- Risk notes: `{{ risk_notes }}`
