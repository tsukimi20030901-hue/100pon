import streamlit as st

st.title("カウンター")

# セッションステートの初期化
if "count" not in st.session_state:
    st.session_state.count = 0

# 現在のカウントを表示
st.metric("現在のカウント", st.session_state.count)

# ボタンを横に並べる
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("＋1", use_container_width=True):
        st.session_state.count += 1
        st.rerun()

with col2:
    if st.button("－1", use_container_width=True):
        st.session_state.count -= 1
        st.rerun()

with col3:
    if st.button("リセット", use_container_width=True):
        st.session_state.count = 0
        st.rerun()