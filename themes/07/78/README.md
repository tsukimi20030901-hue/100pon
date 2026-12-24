# 課題78：複数ページ構成

## 実装内容

Streamlitを用いて、複数ページを持つ学習ダッシュボードを作成した。

st.PageでHome、Tasks、Aboutの各ページを定義し、
st.navigationでナビゲーションを作成した。

ユーザがサイドバーからページを選択すると、
対応するページの内容が表示される。

## ファイル構成

- app.py：ページの登録とナビゲーションの管理
- home.py：学習ダッシュボード
- tasks.py：課題一覧
- about.py：アプリの説明

## 実行方法

```bash
streamlit run app.py
```

## 実行結果

### Home

![Home画面](./images/task78_home.png)

### Tasks

![Tasks画面](./images/task78_tasks.png)

### About

![About画面](./images/task78_about.png)