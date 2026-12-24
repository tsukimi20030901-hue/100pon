import streamlit as st
from components import (
    display_sidebar,
    display_progress,
    display_tasks,
    display_memo
)

st.set_page_config(
    page_title="学習ダッシュボード",
    layout="wide"
)

# サイドバーの表示
name = display_sidebar()

# メイン画面
st.title("学習ダッシュボード")
st.write(f"ようこそ、{name}さん！")

# 学習進捗の表示
display_progress(completed=77, total=100)

st.divider()

# タブの作成
tab1, tab2 = st.tabs(["課題一覧", "学習メモ"])

with tab1:
    display_tasks()

with tab2:
    display_memo()