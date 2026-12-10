import streamlit as st
import pandas as pd

st.title("Segment Insight Panel")

st.subheader("Brief description on each module")
st.write("The Home page provides raw, unfiltered data of buyers/customers. Raw data acts as the starting fuel for machine learning—once cleaned and turned into features, it lets algorithms spot patterns, make predictions, and handle real-world cases. You rarely feed raw data straight into a model because it is often messy, incomplete, or noisy, so turning it into usable inputs is what actually drives accuracy")
st.subheader("1. Executive KPI Summary (Total Clients, Revenue & Average Deal Size")
st.write("• What it compares: High-level portfolio totals—such as active client count, total sales volume, and average property value—broken down or filtered across your buyer segments (Global Investors, First-Time Buyers, Corporate Buyers, and Luxury Buyers)")
st.write("• Why it compares: Gives a quick baseline of overall business health and shows how much each buyer segment contributes to top-line revenue.")
st.write("• How the comparison works: Aggregates cleaned transaction records in real time, dynamically recalculating totals and averages whenever you filter by segment, country, or acquisition purpose.")
st.subheader("2. Buyer Segment Share (Segment Overview Chart)")
st.write("• What it compares: The relative size and revenue weight of each buyer segment side by side.")
st.write("• Why it compares: Highlights whether your market is driven by high-volume, lower-ticket buyers (First-Time Buyers) or low-volume, high-ticket buyers (Luxury and Corporate Buyers).")
st.write("• How the comparison works: Groups the dataset by the assigned ML cluster label and compares both headcount (client_ref count) and cumulative sale_price across segments.")
st.subheader("3. Investor Behavior & Acquisition Purpose (IBD Overview)")
st.write("• What it compares: Residential purchases (Home) versus capital-driven purchases (Investment) across different buyer nationalities (country).")
st.write("• Why it compares: Reveals which regions act as primary sources of foreign investment capital versus local end-user housing demand.")
st.write("• How the comparison works: Cross-tabulates country against acquisition_purpose using grouped counts, displaying side-by-side comparisons for each market.")
st.subheader("4. Property Size vs. Price Valuation (GBA & Clustering Overview)")
st.write("• What it compares: Property floor_area_sqft against sale_price across all buyer profiles.")
st.write("• Why it compares: Identifies pricing tiers, price-per-square-foot benchmarks, and natural breakpoints between budget, mid-market, and luxury properties.")
st.write("• How the comparison works: Plots standardized numerical features (StandardScaler) to map every transaction on a unified scale, visually separating clusters by spending capacity and space preference.")


