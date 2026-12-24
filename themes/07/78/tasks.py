import streamlit as st

st.title("📝 Tasks")
st.subheader("課題一覧")

tasks = [
    "課題75：フォーム入力とイベント処理",
    "課題76：「いつ処理が実行されるか」の制御",
    "課題77：画面の分割とレイアウト",
    "課題78：複数ページ構成"
]

for task in tasks:
    st.write(f"・{task}")