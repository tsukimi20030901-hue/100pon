# テーマ7：UIフレームワーク入門

## 選択トラック

- **トラックB：Streamlit**
- 使用言語：Python
- UIフレームワーク：Streamlit
- 開発環境：VSCode
- 仮想環境：venv

### 選択理由

研究でPythonを用いた推薦システムや生成AIの開発を行っているため、
既存のコードを活用しながら、研究用のデモ画面や評価用のUIを
作成できるStreamlitを選択した。

## 学習目的

- 状態（データ）に基づいて画面を構築する仕組みを理解する
- UIコンポーネントの使い方を学ぶ
- 状態管理と入力イベントの処理を理解する
- ページ構成とアプリケーションの公開方法を学ぶ

---

## 70. プロジェクトの作成と起動

### 目的

Streamlitの開発環境を構築し、Pythonを用いて
Webアプリケーションの初期画面を表示する。

### 実装内容

- venvを用いた仮想環境の作成
- Streamlitのインストール
- `app.py` の作成
- ブラウザ上でのタイトル表示

### プロジェクト構成

```text
70/
├── .gitignore
├── app.py
├── requirements.txt
└── images/
    └── task70.png
```

※ `.venv/` はGitの管理対象外とする。

### プロジェクト作成・起動コマンド

`themes/07/70` ディレクトリ内で以下を実行する。

#### 1. Pythonのバージョン確認

```bash
python3 --version
```

#### 2. 仮想環境の作成

```bash
python3 -m venv .venv
```

#### 3. 仮想環境の有効化

```bash
source .venv/bin/activate
```

#### 4. Streamlitのインストール

```bash
python -m pip install --upgrade pip
python -m pip install streamlit
```

#### 5. 依存ライブラリの記録

```bash
python -m pip freeze > requirements.txt
```

#### 6. アプリケーションの起動

```bash
python -m streamlit run app.py
```

起動後、ブラウザで以下のURLにアクセスする。

http://localhost:8501

### 実装コード

`app.py`

```python
import streamlit as st

st.title("Hello, Streamlit!")
```

### 使用した関数

| 関数 | 役割 |
| --- | --- |
| `st.title()` | 画面上に大きなタイトルを表示する |

### 実行結果

ブラウザ上に「Hello, Streamlit!」と表示されることを確認した。

![課題70の実行結果](70/images/task70.png)

### 学んだこと

Streamlitを利用することで、HTMLやCSSを直接記述せず、
PythonのコードのみでWebアプリケーションの画面を構築できることを学んだ。

また、仮想環境を利用することで、プロジェクトごとに
依存ライブラリを分離して管理できることを確認した。