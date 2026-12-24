# 課題75：フォーム入力とイベント処理

## 実装内容

Streamlitを用いて、入力したタスクをリストに追加する
TODOリストを実装した。

st.form() と st.text_input() を用いて入力フォームを作成し、
送信ボタンの押下時に入力内容をリストに追加した。

また、st.session_state を用いることで、
スクリプトの再実行をまたいでタスクを保持した。

## バニラJSとの比較

バニラJSでは、addEventListener() でボタンの操作を検知し、
DOM操作によってリストの表示を更新する。

一方、Streamlitでは、フォームの送信によって
スクリプト全体が再実行されるため、
st.session_state でリストの状態を保持し、
st.write() で表示を更新する。

## 実行方法

```bash
streamlit run app.py
```

## 実行結果

![課題75の実行結果](./images/task75.png)