import streamlit as st
import time

st.title("キャッシュによる処理時間の比較")


# キャッシュなしの関数
def load_data_without_cache():
    time.sleep(3)
    return "データの読み込みが完了しました。"


# キャッシュありの関数
@st.cache_data
def load_data_with_cache():
    time.sleep(3)
    return "データの読み込みが完了しました。"


# キャッシュなし
st.header("① キャッシュなし")

if st.button("データを読み込む（キャッシュなし）"):
    start = time.perf_counter()

    with st.spinner("読み込み中..."):
        result = load_data_without_cache()

    elapsed = time.perf_counter() - start

    st.success(result)
    st.write(f"処理時間：{elapsed:.3f} 秒")


# キャッシュあり
st.header("② キャッシュあり")

if st.button("データを読み込む（キャッシュあり）"):
    start = time.perf_counter()

    with st.spinner("読み込み中..."):
        result = load_data_with_cache()

    elapsed = time.perf_counter() - start

    st.success(result)
    st.write(f"処理時間：{elapsed:.3f} 秒")