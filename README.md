# SaaS Product Analytics & Customer Retention

## Project Description

This project analyzes a synthetic Software-as-a-Service (SaaS) customer dataset to understand subscription performance, customer acquisition, product engagement and customer churn. It brings together Python-based data analysis, SQL queries, Power BI DAX measures and an interactive Streamlit dashboard to turn customer-level records into business-focused insights.

The dashboard allows users to filter customers by subscription plan, acquisition channel and country, then explore key metrics such as active customers, estimated monthly recurring revenue (MRR), annual recurring revenue (ARR), churn rate and engagement. The analysis is designed to demonstrate how a data analyst can investigate customer trends, compare segments and communicate findings through clear visualizations.

> **Dataset disclosure:** The bundled 600-row customer dataset is synthetic and generated for demonstration. It is not company data, real customer behaviour or actual revenue. All reported metrics are calculated from this sample.

## Project Links

- **Live Dashboard:** [Open the interactive Streamlit app](https://saas-appuct-analytics-danj8gxpdbtrwkpnzzfyvk.streamlit.app/)
- **Portfolio Website:** [Visit my portfolio](https://syedmohammedsaad.github.io)
- **GitHub Repository:** [View the source code](https://github.com/syedmohammedsaad/SaaS-Product-Analytics)

## Skills Demonstrated

- **Python:** Data loading, cleaning, transformation and exploratory data analysis using Pandas.
- **SQL:** KPI calculations, customer segmentation, plan and channel analysis, and cohort-style signup analysis.
- **Power BI / DAX:** Defining reusable measures for customer counts, churn, estimated MRR/ARR, ARPU and engagement.
- **Data Visualization:** Building KPI cards, comparison charts, trend charts and engagement analysis using Plotly.
- **Streamlit:** Developing an interactive dashboard with filters, metric summaries and CSV export.
- **Business Analytics:** Translating data into insights about acquisition channels, subscription plans, customer engagement and churn.
- **Data Storytelling:** Presenting metrics, assumptions and analytical limitations in a recruiter-friendly project.

## Topics Covered

- SaaS subscription and customer analytics
- Customer acquisition channel analysis
- Subscription plan performance and revenue metrics
- Customer churn analysis and segmentation
- Product engagement and feature adoption
- Signup trend and cohort-style analysis
- KPI development using SQL and Power BI DAX
- Interactive dashboard development and data storytelling

## Visualizations

### Customer Mix by Plan and Subscription Status

![Customer mix by plan and subscription status](visuals/plan-mix.svg)

### Acquisition Channel and Churn Comparison

![Acquisition channel and churn comparison](visuals/channel-churn.svg)

The dashboard also includes monthly signup volume, engagement versus feature adoption, and a plan-level churn and engagement summary.

## Key Features

- Interactive filters for subscription plan, acquisition channel and country.
- KPI cards for total customers, active customers, estimated MRR, estimated ARR and churn rate.
- Plotly visualizations for customer mix, acquisition channels, signup trends and engagement.
- Customer-level explorer table with CSV export.
- Separate SQL analysis queries and Power BI DAX measures.

## Run Locally

```bash
git clone https://github.com/syedmohammedsaad/SaaS-Product-Analytics.git
cd SaaS-Product-Analytics
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## KPI Definitions

- **Active customer:** A record whose status is Active.
- **Customer churn rate:** Churned records divided by all records in the selected dataset.
- **Estimated MRR:** Sum of monthly prices for active records.
- **Estimated ARR:** Estimated MRR multiplied by 12, assuming the active snapshot persists.
- **Active ARPU:** Estimated MRR divided by active customers.

## Business Questions

- Which subscription plans contribute most to estimated active MRR?
- Which acquisition channels bring in the most customers?
- How does churn vary across subscription plans and acquisition channels?
- Do engagement and feature adoption differ by customer status?
- Which customer segments may warrant further investigation?

## Tools & Technologies

Python · Pandas · Plotly · Streamlit · SQL · Power BI · DAX · Git · GitHub

## Limitations

- The dataset is a synthetic cross-sectional snapshot, not event-level product usage.
- Churn is represented by customer status, not a survival or causal model.
- The signup chart shows signup volume; it is not a true retention cohort analysis.
- Low-engagement filters are exploratory and are not validated churn predictions.
- CAC, LTV, GRR and NRR are not calculated because the required cost and billing history is unavailable.
