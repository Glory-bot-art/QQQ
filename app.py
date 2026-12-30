import streamlit as st
from main import calendar

st.title ("Market News")
data = calendar()

st.write(data)