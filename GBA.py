import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Here is the Geographic Buyer Analysis:")

#MULTI-SELECT PIE CHART
# 1. Multiselect data
df = pd.read_csv("clients.csv")
st.subheader("Buyer Segmentation by region")

a = df["region"].unique()
selected = st.multiselect(
    label="Select the region whose analysis you would like to view:",
    options=a.tolist(),
    default=a.tolist(),
)

# 2. Filter, count and reset index
filt_data = (
    df[df["region"].isin(selected)]["region"].value_counts().reset_index()
)
filt_data.columns = ["region", "count"]

if not filt_data.empty:
  pie = px.pie(
      filt_data,
      names="region",
      values="count",  
      title="Region-Wise Contribution in Sales",
  )
  pie.update_traces(textinfo="label+percent")
  st.plotly_chart(pie, use_container_width=True)


#LINE CHART
st.subheader("Demographical Investment Motivation: Customer Demographics")
counts=df["country"].value_counts().reset_index()
counts.columns = ["country", "count"]

st.line_chart(
    counts,
    x="country",
    y="count",
    x_label="Country",
    y_label="Number of Customers",
    color=["violet"],
)

#DOUBLE BAR CHART
st.subheader("Geographic Differences in Investor Behaviour")
invtype= df[["country","acquisition_purpose"]].value_counts().reset_index(name="count")
dbchart = px.bar(
    invtype,
    x="country",
    y="count",
    color="acquisition_purpose",
    barmode="group",
    title="Geographic Distribution of Customers",
    )
st.plotly_chart(dbchart, use_container_width=True)
