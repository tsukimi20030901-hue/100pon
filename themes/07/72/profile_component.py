import streamlit as st


def display_profile(name, university, laboratory, image_path):
    with st.container(border=True):
        col1, col2 = st.columns([1, 3])

        with col1:
            st.image(image_path, width=100)

        with col2:
            st.subheader(name)
            st.write(f"所属：{university}")
            st.write(f"研究室：{laboratory}")