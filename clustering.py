from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import plotly.express as px
import pandas as pd
import streamlit as st


st.title("Welcome to Buyer Segmentation Overview!")
df = pd.read_csv("properties.csv")
df["sale_price"] = df["sale_price"].replace({r"\$": "", ",": ""}, regex=True).astype(float)
scaler = StandardScaler()
scaled = scaler.fit_transform(df[["sale_price","floor_area_sqft"]])

kmeans = KMeans(n_clusters=2)
df['cluster'] = kmeans.fit_predict(scaled)

st.subheader("Cluster Distribution")
st.dataframe(df, use_container_width=True)

st.subheader("Visualisation of Cluster Distribution")
st.scatter_chart(df, x="floor_area_sqft", y="sale_price", color='cluster')



st.set_page_config(page_title="Real Estate Buyer Clusters", layout="wide")
st.title("4 Buyer Segmentation Clusters Dashboard")

@st.cache_data
def df_datas():
    clients=pd.read_csv("clients.csv")
    properties=pd.read_csv("properties.csv")

    properties["sale_price"] = pd.to_numeric(
    properties["sale_price"].astype(str).str.replace(r"[\$,\s]", "", regex=True),
    errors="coerce")

    sales_x = pd.DataFrame(properties.dropna(subset=["client_ref","sale_price"]))

    sales_x["client_ref"] = (sales_x["client_ref"].astype(str).str.replace(r"\s+", "", regex = True))
    clients["client_id"] = (clients["client_id"].astype(str).str.replace(r"\s+", "", regex = True))
    dob = pd.to_datetime(clients["date_of_birth"], errors = "coerce")
    clients["age"] = 2026 - dob.dt.year
    totalpur=(sales_x.groupby("client_ref")["listing_id"].count().reset_index(name="total_pur"))
    df = pd.merge(sales_x, clients, left_on = "client_ref", right_on = "client_id")
    df = pd.merge(df, totalpur, on = "client_ref", how = "left")
    return df

df = df_datas()

#sidebar
st.sidebar.header("Cluster Filters")
minprice=int(df["sale_price"].min())
maxprice=int(df["sale_price"].max())

luxeminmax = st.sidebar.slider("Price Level (in $) for Luxury Buyers", min_value=minprice, max_value=maxprice,)

youngage = st.sidebar.slider("Age-wise Investors : Younger Buyers", min_value=18, max_value=40,)
domestic_count=st.sidebar.selectbox("Select Domestic Country",
                                options=df["country"].dropna().unique(),)

#values to be displayed
df["actualginv"] = (
    (df["acquisition_purpose"] == "Investment")
    & (df["country"] != domestic_count)
    & (df["sale_price"] >= minprice)
    )

df["firstbuyer"] = (
    (df["total_pur"] == 1)
    &(df["age"]<= youngage)
    &(df["loan_applied"] == "Yes")
    )

df["corpbuyer"] = (
    (df["client_type"] == "Company")
    & (df["total_pur"] >1))

df["luxeinv"] = (
    (df["satisfaction_score"]>=4)
    & (df["acquisition_purpose"] == "Investment")
    & (df["sale_price"] >= luxeminmax)
    )

#cluster columns
c1, c2, c3, c4 = st.columns(4)
c1.metric("C1 . Global Investors : High Income, Investment Purchases",
          df[df["actualginv"]]["client_ref"].nunique(),)

c2.metric("C2 . First Time Buyers : Younger, Loan Dependent Customers",
          df[df["firstbuyer"]]["client_ref"].nunique(),)

c3.metric("C3 . Corporate Buyers : Companies Purchasing Multiple Units",
          df[df["corpbuyer"]]["client_ref"].nunique(),)

c4.metric("C4 . Luxury Investors : High Satisfaction, Large Investments",
          df[df["luxeinv"]]["client_ref"].nunique(),)

st.divider()

#tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "C1 . Global Investors : High Income, Investment Purchases",
    "C2 . First Time Buyers : Younger, Loan Dependent Customers",
    "C3 . Corporate Buyers : Companies Purchasing Multiple Units",
    "C4 . Luxury Investors : High Satisfaction, Large Investments",])

def render_cluster_view(tab, flag_col, cluster_name, ):
    with tab:
        clusterdf = df[df[flag_col]]
        if clusterdf.empty:
            return

        fig = px.scatter(clusterdf, x="floor_area_sqft", y="sale_price",template="plotly_white",)
        st.plotly_chart(fig, use_container_width=True)

render_cluster_view(tab1, "actualginv","C1 . Global Investors : High Income, Investment Purchases",)
render_cluster_view(tab2, "firstbuyer", "C2 . First Time Buyers : Younger, Loan Dependent Customers",)
render_cluster_view(tab3, "corpbuyer", "C3 . Corporate Buyers : Companies Purchasing Multiple Units",)
render_cluster_view(tab4, "luxeinv", "C4 . Luxury Investors : High Satisfaction, Large Investments" ,)

          


