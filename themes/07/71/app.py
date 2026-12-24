import streamlit as st
from profile_component import show_profile

st.set_page_config(
    page_title="My Profile",
    page_icon="🌷"
)

st.title("Self Introduction")

show_profile()