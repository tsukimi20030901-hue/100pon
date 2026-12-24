# 課題76：「いつ処理が実行されるか」の制御

## 実装内容

Streamlitを用いて、キャッシュの有無による処理時間の違いを比較した。

time.sleep(3) を用いて時間のかかる処理を再現し、
@st.cache_data を付けた関数と付けていない関数を作成した。

また、time.perf_counter() を用いて処理時間を計測した。

## app.pyのコード
```bash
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
```

## 動作確認

- キャッシュなし：ボタンを押すたびに約3秒かかる。
- キャッシュあり：初回は約3秒かかるが、2回目以降は高速に結果を取得できる。

## 実行タイミングについて

Streamlitでは、ボタン操作のたびにスクリプト全体が再実行される。

キャッシュなしの場合、関数が呼び出されるたびに
時間のかかる処理が実行される。

一方、@st.cache_data を使用した場合、
初回の実行結果が保存され、同じ条件で関数を呼び出すと、
保存済みの結果を取得するため、重い処理の再実行を省略できる。

## 実行方法

```bash
streamlit run app.py
```

## 実行結果

![課題76の実行結果](./images/task76.png)