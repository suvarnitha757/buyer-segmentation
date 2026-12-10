import streamlit as st
import pandas as pd

st.title("Segment Insight Panel")

st.subheader("Brief description on each module")
st.write("The Home page provides raw, unfiltered data of buyers/customers. Raw data acts as the starting fuel for machine learning—once cleaned and turned into features, it lets algorithms spot patterns, make predictions, and handle real-world cases. You rarely feed raw data straight into a model because it is often messy, incomplete, or noisy, so turning it into usable inputs is what actually drives accuracy")
st.write("Buyer Segmentation Overview distributes data and forms clusters to show similarities and patterns in various aspects like loan dependency, age, income class and different needs of the investors/buyers") 
st.write("Investor Behaviour Dashboard shows how the behaviour of investor changes and reacts with every other conditions")
st.write("Geographic Buyer Analysis shows the demographic differences and motivations among buyers")
