# 課題41：シンプルなHTTPサーバ

## やったこと

Node.jsとExpressを使用して、シンプルなHTTPサーバを実装した。

ルートURL（/）にGETリクエストを送信すると、
「Hello, API!」という文字列を返すようにした。

## 実行結果

### サーバの起動

```bash
npm start
```

```text
Server is running at http://localhost:3000
```

### curlによる動作確認

```bash
curl http://localhost:3000/
```

```text
Hello, API!
```

### HTTPレスポンスの確認

```bash
curl -i http://localhost:3000/
```

HTTPステータスコード：200 OK

レスポンスボディ：Hello, API!

