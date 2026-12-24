import streamlit as st

st.set_page_config(
    page_title="学習ダッシュボード",
    layout="wide"
)

# 各ページを定義
home = st.Page("home.py", title="Home", default=True)
tasks = st.Page("tasks.py", title="Tasks")
about = st.Page("about.py", title="About")

# ナビゲーションを作成
pg = st.navigation([home, tasks, about])

# 選択されたページを実行
pg.run()
