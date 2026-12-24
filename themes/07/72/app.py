import streamlit as st
from pathlib import Path
from profile_component import display_profile

BASE_DIR = Path(__file__).resolve().parent

st.title("プロフィール一覧")

# 1人目のプロフィール
display_profile(
    name="Tsukimi",
    university="九州大学大学院",
    laboratory="コンテンツ環境デザイン研究室",
    image_path=str(BASE_DIR / "images" / "profile1.png")
)

# 2人目のプロフィール
display_profile(
    name="Taro",
    university="東京大学大学院",
    laboratory="情報科学研究室",
    image_path=str(BASE_DIR / "images" / "profile2.png")
)