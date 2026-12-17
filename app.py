from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="SaaS Product Analytics", page_icon="📊", layout="wide")
st.markdown("""<style>
.block-container{padding-top:2rem;max-width:1500px}
[data-testid="stMetric"]{background:#101b2d;border:1px solid #263b55;padding:14px;border-radius:12px}
</style>""",unsafe_allow_html=True)
st.title("SaaS Product Analytics")
st.caption("Subscription health · Acquisition · Engagement · Retention | Synthetic portfolio dataset")
df=pd.read_csv(Path(__file__).parent/"data"/"saas_customers.csv",parse_dates=["signup_date","churn_date"])
df["signup_month"]=df.signup_date.dt.to_period("M").astype(str)
df["churned"]=df.status.eq("Churned")
st.sidebar.header("Explore the data")
plans=st.sidebar.multiselect("Subscription plan",sorted(df.plan.unique()),default=sorted(df.plan.unique()))
channels=st.sidebar.multiselect("Acquisition channel",sorted(df.acquisition_channel.unique()),default=sorted(df.acquisition_channel.unique()))
countries=st.sidebar.multiselect("Country",sorted(df.country.unique()),default=sorted(df.country.unique()))
f=df[df.plan.isin(plans)&df.acquisition_channel.isin(channels)&df.country.isin(countries)].copy()
if f.empty:
 st.warning("No rows match these filters."); st.stop()
active=f[f.status.eq("Active")]
mrr=active.monthly_price.sum()
a,b,c,d,e=st.columns(5)
a.metric("Customers",f"{len(f):,}")
b.metric("Active",f"{len(active):,}",f"{len(active)/len(f):.1%} of sample")
c.metric("Estimated MRR",f"${mrr:,.0f}")
d.metric("Estimated ARR",f"${mrr*12:,.0f}")
e.metric("Customer churn",f"{f.churned.mean():.1%}")
st.caption("Snapshot estimates from synthetic data; not real company revenue or performance.")
l,r=st.columns(2)
with l:
 st.subheader("Plan mix by status")
 q=f.groupby(["plan","status"],as_index=False).size()
 st.plotly_chart(px.bar(q,x="plan",y="size",color="status",barmode="stack",labels={"size":"Customers","plan":"Plan"}),use_container_width=True)
with r:
 st.subheader("Acquisition channels")
 q=f.groupby("acquisition_channel",as_index=False).agg(customers=("customer_id","count"),churn_rate=("churned","mean"))
 st.plotly_chart(px.bar(q,x="acquisition_channel",y="customers",color="churn_rate",color_continuous_scale="Tealgrn",labels={"customers":"Customers","churn_rate":"Churn rate"}),use_container_width=True)
l,r=st.columns(2)
with l:
 st.subheader("Monthly signup cohorts")
 q=f.groupby("signup_month",as_index=False).size()
 st.plotly_chart(px.line(q,x="signup_month",y="size",markers=True,labels={"signup_month":"Signup month","size":"New customers"}),use_container_width=True)
with r:
 st.subheader("Engagement and feature adoption")
 st.plotly_chart(px.scatter(f,x="sessions_30d",y="feature_adoption_pct",color="status",size="monthly_price",hover_data=["plan","acquisition_channel","nps"],labels={"sessions_30d":"Sessions (30 days)","feature_adoption_pct":"Feature adoption (%)"}),use_container_width=True)
st.subheader("Plan-level churn and engagement")
q=f.groupby("plan",as_index=False).agg(churn_rate=("churned","mean"),avg_sessions=("sessions_30d","mean"),avg_adoption=("feature_adoption_pct","mean"),avg_nps=("nps","mean"))
st.dataframe(q.style.format({"churn_rate":"{:.1%}","avg_sessions":"{:.1f}","avg_adoption":"{:.1f}%","avg_nps":"{:.1f}"}),use_container_width=True,hide_index=True)
st.subheader("Customer explorer")
st.dataframe(f.sort_values("signup_date",ascending=False),use_container_width=True,hide_index=True)
st.download_button("Download filtered CSV",f.to_csv(index=False).encode(), "filtered_customers.csv","text/csv")
st.info("Synthetic data is for portfolio demonstration only. Do not interpret relationships as causal or predictive.")
