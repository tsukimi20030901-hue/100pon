# 課題43：POSTリクエストでのデータの受け取りとJSONでの応答

## やったこと

Node.jsとExpressを使用して、POSTリクエストに対応したAPIを実装した。

`/api/echo` にJSONデータをPOSTすると、受け取ったデータをそのままJSON形式で返すようにした。

また、`express.json()` ミドルウェアを導入し、リクエストボディに含まれるJSONデータを解析できるようにした。

## 実行結果

### サーバの起動

```bash
npm start
```

### JSONデータのPOST

```bash
curl -X POST http://localhost:3000/api/echo \
-H "Content-Type: application/json" \
-d '{"name":"Ojosama","message":"Hello, API!"}'
```

### レスポンス

```json
{"name":"Ojosama","message":"Hello, API!"}
```

### HTTPレスポンスの確認

```bash
curl -i -X POST http://localhost:3000/api/echo \
-H "Content-Type: application/json" \
-d '{"name":"Ojosama","message":"Hello, API!"}'
```

HTTPステータスコード：200 OK

Content-Type：application/json
