# 課題45：パスパラメータでデータを取得するAPIの作成

## やったこと

Node.jsとExpressを使用して、パスパラメータによって特定のデータを取得するAPIを実装した。

`/api/items/:id` というパスを設定し、URLから取得したIDと一致するデータを返すようにした。

また、該当するデータが存在しない場合は、HTTPステータスコード404とJSON形式のエラーメッセージを返すようにした。

## 実行結果

### サーバの起動

```bash
npm start
```

### ① 存在するIDの場合

```bash
curl -i http://localhost:3000/api/items/2
```

```json
{"id":2,"name":"Ojosama Item 2"}
```

HTTPステータスコード：200 OK

### ② 存在しないIDの場合

```bash
curl -i http://localhost:3000/api/items/99
```

```json
{"error":"Item not found"}
```

HTTPステータスコード：404 Not Found
