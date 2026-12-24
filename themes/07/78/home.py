import streamlit as st

st.title("🏠 Home")
st.subheader("学習ダッシュボード")

st.write("学習の進捗状況を確認できます。")

col1, col2 = st.columns(2)

with col1:
    st.metric("完了課題数", 78)

with col2:
    st.metric("残り課題数", 22)

st.progress(0.78)