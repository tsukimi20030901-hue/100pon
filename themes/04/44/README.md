# 課題44：一覧を返すAPIの実装

## やったこと

Node.jsとExpressを使用して、一覧データを返すAPIを実装した。

`/api/items` にGETリクエストを送信すると、idとnameを持つオブジェクトの配列をJSON形式で返すようにした。

## 実行結果

### サーバの起動

```bash
npm start
```

### curlによる動作確認

```bash
curl http://localhost:3000/api/items
```

### レスポンス

```json
[
  {"id":1,"name":"Ojosama Item 1"},
  {"id":2,"name":"Ojosama Item 2"},
  {"id":3,"name":"Ojosama Item 3"}
]
```

### HTTPレスポンスの確認

```bash
curl -i http://localhost:3000/api/items
```

HTTPステータスコード：200 OK

Content-Type：application/json
