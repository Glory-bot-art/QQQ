import streamlit as st
from main import calendar

st.title("Market News")
data = calendar()

col1,col2 = st.columns(2)

with col1:
    if not data["today"]:
        st.info("No high impact News today")
    else:
        for event in data["today"]:
            with st.container(border=True):
                st.write(f"{event['title']}")
                st.caption(f"{event["time"]}")

with col2:
    if not data["tomorrow"]:
        st.info("No high impact news Tommrow")
    else:
        for event in data["tomorrow"]:
            with st.container(border=True):
                st.write(f"**{event['title']}**")
                st.caption(f"{event['time']}")
