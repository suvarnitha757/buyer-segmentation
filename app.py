import pandas as pd
import numpy as np
import streamlit as st

st.header("WELCOME TO STREAMLIT DASHBOARD OF Unified Mentor & Parcl Co Limited!")
st.write("Designed and coded for Internship purposes by Suvarnitha Pillapaka, Intern, Unified Mentor.")

st.title("📌 Home")
st.subheader("Actual Property Values and Details")
df = pd.read_csv("properties.csv")
df['client_ref'] = df['client_ref'].fillna('NA')
st.dataframe(df, use_container_width=True)

st.subheader("Actual Client Values and Details")
df2 = pd.read_csv("clients.csv")
st.dataframe(df2, use_container_width=True)

