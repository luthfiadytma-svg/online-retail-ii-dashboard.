# Test Report — Online Retail II Dashboard

Date: 11 December 2026

## Completed checks

- `app.py` passed Python bytecode compilation (`py_compile`).
- Seven navigation paths passed a Streamlit-stub smoke test using small fixtures. These fixtures were used only to test code paths and are not included as project data.
- Seven navigation paths also passed a second smoke test using the actual CSV/CSV.GZ exports built from the uploaded Online Retail II workbook.
- The two independently selected date ranges were checked against the actual invoice-level export; the default ranges are adjacent, non-overlapping periods.
- Data reconciliation passed: total revenue and quantity agree across monthly, product, country, invoice-level, and product-daily summaries.
- RFM export contains 5,853 unique identified customers and no null Customer ID values.
- The app requires both granular exports (`invoice_summary.csv.gz`, `product_sales_daily.csv.gz`) to prevent partial date/product filtering from being presented as a complete analysis.
- Notebook JSON is valid; the embedded app source and requirements cell were syntax-checked and synchronized with the standalone source files.

## Actual data reconciliation

| Export | Rows | Revenue (GBP) |
|---|---:|---:|
| Monthly summary | 25 | 19,643,314.66 |
| Product summary | 4,856 | 19,643,314.66 |
| Country summary | 43 | 19,643,314.66 |
| Invoice summary | 41,356 | 19,643,314.66 |
| Product daily summary | 582,973 | 19,643,314.66 |
| RFM customers | 5,853 | 17,068,582.74 |

The RFM Monetary total is lower because RFM intentionally includes only transactions with a valid Customer ID. Sales, product, and country summaries retain eligible product transactions without Customer ID.

## Limitations not represented as completed

- Streamlit itself is not installed in the build runtime, so a real browser/UI session was not launched. The code paths were exercised with a Streamlit API stub. The deployment environment installs Streamlit from `requirements.txt` (minimum 1.40).
- The current package's `association_rules.csv` and `frequent_itemsets.csv` are empty placeholders because `mlxtend` could not be installed in this offline runtime. The notebook now installs `mlxtend` in its runtime before the Apriori cells; run those cells and the export cell to generate the actual rules before uploading if the supplementary Apriori panel is required.
- No changes have been pushed to GitHub or Streamlit Community Cloud. The existing deployment URL is therefore not changed by this local source package.
