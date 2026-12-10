import streamlit as st

page = st.navigation(
    [
        st.Page("app.py", title="Home", icon="📌"),
        st.Page("clustering.py", title="Buyer Segmentation Overview", icon="📈"),
        st.Page("IBD.py", title="Investor Behaviour Dashboard", icon="📊"),
        st.Page("GBA.py", title="Geographic Buyer Analysis", icon="🌍"),
        st.Page("SIP.py", title="Segment Insights Panel", icon="📄"),
    ]
)
page.run()
