import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Welcome to Investor Behavior Dashboard!")

df = pd.read_csv("properties.csv")

df["sale_price"] = (
    df["sale_price"]
    .astype(str)
    .str.replace(r"[^\d.]", "", regex=True)
    )

#1. top sales and bottom sales charts (2)
df["sale_price"] = pd.to_numeric(df["sale_price"], errors="coerce")
df = df.dropna(subset=["sale_price"])

top5 = df.nlargest(5, "sale_price")
bottom5 = df.nsmallest(5, "sale_price")

st.subheader("Top 5 Sale Prices")
st.bar_chart(
    top5,
    x="unit_category",
    y="sale_price",
    x_label="Unit Category",
    y_label="Sale Price (in $)",
    color="unit_category",
)

st.subheader("Bottom 5 Sale Prices")
st.bar_chart(
    bottom5,
    x="unit_category",
    y="sale_price",
    x_label="Unit Category",
    y_label="Sale Price (in $)",
    color="unit_category",
)


#2. investor motivation vs client types (1)
df2= pd.read_csv("clients.csv")

st.subheader("Different Types of Buyers: Investment Motivation between Client Types")
fig = px.pie(
    df2,
    names= "client_type",
    color_discrete_sequence=["violet","grey"],
    
)
st.plotly_chart(fig, use_container_width=True)


#3. loan applied or not (1)

st.subheader("Customer Financing Patterns: Loan Behaviour of Investors")
loans = df2["loan_applied"].value_counts().reset_index()
loans.columns=["yorn","count"]
st.bar_chart(
    loans,
    x="yorn",
    y="count",
    x_label="Number of Customers",
    y_label="Loan Applied (Yes / No)",
    color=["orange"],
    horizontal=True
)
    
