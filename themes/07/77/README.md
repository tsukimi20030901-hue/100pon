# 課題77：画面の分割とレイアウト

## 実装内容

Streamlitを用いて、学習ダッシュボードを作成した。

st.sidebarでユーザ情報の入力欄を設け、
st.columnsで学習進捗を横並びに表示した。

また、st.tabsを用いて課題一覧と学習メモの
表示領域を切り替えられるようにした。

各部品をcomponents.pyに関数として定義し、
app.pyからimportすることで、1つの画面を構成した。

## ファイル構成

- app.py：画面全体の構成
- components.py：各部品の表示処理

## 実行方法

```bash
streamlit run app.py
```

## 実行結果

![課題77の実行結果](./images/task77.png)