import streamlit as st

st.title("TODOリスト")

# セッションステートの初期化
if "todos" not in st.session_state:
    st.session_state.todos = []

# 入力フォーム
with st.form("todo_form", clear_on_submit=True):
    task = st.text_input("タスクを入力")
    submitted = st.form_submit_button("追加")

# ボタン押下時にリストへ追加
if submitted and task.strip():
    st.session_state.todos.append(task.strip())

# TODOリストの表示
st.header("タスク一覧")

if st.session_state.todos:
    for i, todo in enumerate(st.session_state.todos, start=1):
        st.write(f"{i}. {todo}")
else:
    st.write("タスクはまだありません。")