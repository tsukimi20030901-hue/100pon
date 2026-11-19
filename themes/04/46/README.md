# 46. POSTでデータを追加するAPIの作成

---
## やったこと
- POST `/api/items` で新しいアイテムを追加するAPIを実装した。
- リクエストボディから `name` を取得し、配列に追加するようにした。
- `name` が空、または文字列でない場合は400 Bad Requestを返すようにした。
- 正常に追加できた場合は201 Createdと追加したアイテムを返すようにした。
- GET `/api/items` で追加後の一覧を確認できるようにした。

---
## 実行結果
### アイテムの追加

```bash
curl -i -X POST http://localhost:3000/api/items \
-H "Content-Type: application/json" \
-d '{"name":"Ojosama New Item"}'
```

結果：HTTP 201 Created

```json
{
  "id": 4,
  "name": "Ojosama New Item"
}
```

### nameが空の場合

```bash
curl -i -X POST http://localhost:3000/api/items \
-H "Content-Type: application/json" \
-d '{"name":""}'
```

結果：HTTP 400 Bad Request

```json
{
  "error": "name is required"
}
```

### 追加後の一覧確認

```bash
curl http://localhost:3000/api/items
```

結果：追加したアイテムが一覧に含まれていることを確認した。
