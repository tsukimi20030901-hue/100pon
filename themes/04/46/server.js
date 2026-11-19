const express = require('express');
const app = express();
const PORT = 3000;

// JSON形式のリクエストボディを解析する
app.use(express.json());

// アイテムを管理する配列
const items = [
    { id: 1, name: 'Ojosama Item 1' },
    { id: 2, name: 'Ojosama Item 2' },
    { id: 3, name: 'Ojosama Item 3' }
];

// POST /api/items：新しいアイテムを追加する
app.post('/api/items', (req, res) => {
    const name = req.body.name;

    // nameが空、または文字列でない場合は400を返す
    if (typeof name !== 'string' || name.trim() === '') {
        return res.status(400).json({
            error: 'name is required'
        });
    }

    // 新しいアイテムを作成する
    const newItem = {
        id: items.length > 0
            ? Math.max(...items.map(item => item.id)) + 1
            : 1,
        name: name.trim()
    };

    // 配列に追加する
    items.push(newItem);

    // 追加したアイテムを201で返す
    res.status(201).json(newItem);
});

// GET /api/items：アイテム一覧を返す（追加結果の確認用）
app.get('/api/items', (req, res) => {
    res.json(items);
});

app.listen(PORT, () => {
    console.log(`Server is running at http://localhost:${PORT}`);
});