# 課題42：GETリクエストとクエリパラメータに対応したAPIの作成

## やったこと

Node.jsとExpressを使用して、GETリクエストに対応したAPIを実装した。

`/api/greet` にアクセスするとJSON形式で挨拶を返すようにした。

また、クエリパラメータからnameを取得し、指定された名前に応じてメッセージを変更する機能を実装した。

## 実行結果

### ① クエリパラメータなし

```bash
curl http://localhost:3000/api/greet
```

```json
{"message":"Hello!"}
```

### ② クエリパラメータあり

```bash
curl "http://localhost:3000/api/greet?name=Tanaka"
```

```json
{"message":"Hello, Tanaka!"}
```