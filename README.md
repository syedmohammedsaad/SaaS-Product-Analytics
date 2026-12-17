# SaaS Product Analytics & Customer Retention

An end-to-end analytics portfolio project exploring subscription performance, customer acquisition, engagement and churn using a reproducible synthetic SaaS dataset.

> **Data transparency:** The included customer data is synthetically generated for demonstration and learning. It does not represent a real company, customer base, or actual revenue. KPI values shown by the dashboard are calculated from this dataset and should not be presented as real business outcomes.

## Project objectives
- Monitor subscription health with active customers, estimated MRR/ARR and churn rate.
- Compare acquisition channels and subscription plans.
- Explore customer engagement through sessions, feature adoption, support tickets and NPS.
- Identify customer segments that may warrant further retention investigation.
- Provide reproducible analysis with Python, SQL and Power BI measures.

## Dashboard preview
Run the Streamlit app to explore interactive filters, KPI cards, charts, customer-level records and CSV export.

## Visualizations
1. Customer mix by subscription plan and status.
2. Acquisition channel volume and churn-rate comparison.
3. Monthly signup cohort trend.
4. Engagement vs. feature-adoption scatter plot.
5. Plan-level churn and engagement summary.

## Tech stack
Python · Pandas · Plotly · Streamlit · SQL · Power BI (DAX)

## Run locally
```bash
git clone https://github.com/syedmohammedsaad/SaaS-Product-Analytics.git
cd SaaS-Product-Analytics
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Repository structure
```text
SaaS-Product-Analytics/
├── app.py
├── data/
│   └── saas_customers.csv
├── sql/
│   └── analysis.sql
├── powerbi/
│   └── dax_measures.dax
├── requirements.txt
└── README.md
```

## Business questions to investigate
- Which subscription plan contributes the largest share of estimated active MRR?
- Which acquisition channels bring the largest customer volume?
- Do churned customers show lower engagement or feature adoption in this sample?
- Which plan or segment has the highest churn rate?
- Which active customers meet the exploratory low-engagement rule?

## Important metric definitions
- **Active customer:** customer record with status = Active.
- **Customer churn rate:** churned customer records divided by all customer records in the selected sample.
- **Estimated MRR:** sum of monthly subscription prices for active records.
- **Estimated ARR:** estimated MRR multiplied by 12; assumes the current active subscription snapshot remains unchanged.
- **ARPU (active):** estimated MRR divided by active customers.

These are simplified portfolio definitions. A production SaaS business would require transaction-level billing, refunds, upgrades/downgrades, contract terms, partial-month handling and a time-aware cohort model.

## Limitations
- Synthetic cross-sectional customer snapshot; no actual event-level history.
- Churn is represented as a status and date, not a full survival/time-series model.
- No causal claims can be made about engagement and churn.
- Cohort chart shows signup volumes, not month-by-month cohort retention. A true retention heatmap requires event or periodic customer snapshot data.
- The rule-based attention segment is exploratory and is not a validated churn prediction model.

## Next analytical extensions
- Add event-level product usage and month-by-month customer snapshots.
- Build a true cohort retention matrix and conversion funnel.
- Add acquisition cost (CAC), lifetime value (LTV), gross revenue retention and net revenue retention when suitable data exists.
- Validate churn drivers with out-of-time testing before considering a predictive model.
