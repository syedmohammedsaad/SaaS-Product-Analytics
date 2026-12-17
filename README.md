# SaaS Product Analytics & Customer Retention

An end-to-end portfolio project exploring subscription health, acquisition, engagement and churn with Python, SQL, Power BI measures and an interactive Streamlit dashboard.

> **Dataset disclosure:** The bundled 600-row customer dataset is synthetic, generated for demonstration. It is not company data, real customer behaviour or actual revenue. All metrics are calculated from this sample.

## Live dashboard
[Launch the interactive Streamlit app](https://saas-appuct-analytics-danj8gxpdbtrwkpnzzfyvk.streamlit.app/)

## Included
- Interactive Streamlit dashboard with filters, KPI cards, Plotly charts and CSV export.
- Synthetic customer dataset.
- SQL business analysis queries and Power BI DAX measures.
- Metric definitions, business questions and limitations.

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

## Visualizations
1. Customer mix by plan and subscription status.
2. Acquisition-channel volume and churn-rate comparison.
3. Monthly signup cohort volume (not a retention heatmap).
4. Engagement versus feature adoption.
5. Plan-level churn and engagement summary.

## KPI definitions
- Active customer: record whose status is Active.
- Customer churn rate: churned records / all filtered records.
- Estimated MRR: sum of monthly prices for active records.
- Estimated ARR: estimated MRR × 12; assumes the active snapshot persists.
- Active ARPU: estimated MRR / active customers.

Production metrics require time-aware billing and customer snapshots, credits/refunds, upgrades, downgrades and contract terms.

## Business questions
- Which plans contribute most to estimated active MRR?
- Which acquisition channels bring the most customers?
- How do churn rates vary across plans and channels?
- Do engagement and feature adoption differ by status?
- Which active customer segments may merit further investigation?

## Limitations
- Synthetic cross-sectional snapshot, not event-level product usage.
- Churn is represented as a status, not a survival or causal model.
- Cohort chart shows signup volume only; true retention requires monthly activity snapshots.
- Low-engagement filters are exploratory rules, not validated churn predictions.
- CAC, LTV, GRR and NRR are not calculated because required cost and billing history is unavailable.

## Stack
Python · Pandas · Plotly · Streamlit · SQL · Power BI DAX
