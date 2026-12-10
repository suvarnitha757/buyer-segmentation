import streamlit as st

page = st.navigation(
    [
        st.Page("app_pages/app.py", title="Home", icon="📌"),
        st.Page("app_pages/clustering.py", title="Buyer Segmentation Overview", icon="📈"),
        st.Page("app_pages/IBD.py", title="Investor Behaviour Dashboard", icon="📊"),
        st.Page("app_pages/GBA.py", title="Geographic Buyer Analysis", icon="🌍"),
        st.Page("app_pages/SIP.py", title="Segment Insights Panel", icon="📄"),
    ]
)
page.run()
