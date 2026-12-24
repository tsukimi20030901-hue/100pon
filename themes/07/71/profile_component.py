import streamlit as st
from pathlib import Path


def show_profile():
    st.header("My Profile")


    # 自己紹介
    st.subheader("牧野")
    st.write("大学院生")
    st.write("研究分野：生成AI・推薦システム")

    st.subheader("Hobbies")
    st.write("💚 みっちー")
    st.write("🎹 ピアノ")
    st.write("🎾 テニス")