import streamlit as st


# サイドバーの部品
def display_sidebar():
    st.sidebar.header("設定")
    name = st.sidebar.text_input("ユーザ名", value="User")
    return name


# 学習進捗の部品
def display_progress(completed, total):
    col1, col2 = st.columns(2)

    with col1:
        st.metric("完了課題数", completed)

    with col2:
        st.metric("残り課題数", total - completed)

    st.progress(completed / total)


# 課題一覧の部品
def display_tasks():
    st.subheader("課題一覧")
    tasks = [
        "課題75：フォーム入力とイベント処理",
        "課題76：処理の実行タイミング",
        "課題77：画面の分割とレイアウト"
    ]

    for task in tasks:
        st.write(f"・{task}")


# 学習メモの部品
def display_memo():
    st.subheader("学習メモ")
    st.text_area("学習内容を記録してください")