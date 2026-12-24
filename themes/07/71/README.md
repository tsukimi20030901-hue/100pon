---

## 71. 最初の部品（コンポーネント）の作成

### 目的

自己紹介を表示する処理を関数として定義し、
メイン画面から呼び出すことで、
UIの部品化と再利用の仕組みを学ぶ。

### 実装内容

- `show_profile()` 関数の作成
- プロフィール画像・名前・研究分野・趣味の表示
- `app.py` からの関数の呼び出し
- 表示処理のファイル分割

### ファイル構成

```text
71/
├── .gitignore
├── app.py
├── profile.py
├── requirements.txt
└── images/
    ├── profile.png
    └── task71.png
```

### 実行方法

`themes/07/71` に移動し、以下を実行する。

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

### 実行結果

自己紹介の部品をメイン画面に組み込み、
プロフィールが表示されることを確認した。

![課題71の実行結果](71/images/task71.png)

### 学んだこと

画面の表示処理を関数として定義することで、
メイン画面と各部品の処理を分離できることを学んだ。

また、別ファイルに関数を定義して読み込むことで、
コードの可読性や再利用性を高められることを理解した。