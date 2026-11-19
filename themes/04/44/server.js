const express = require('express');

// Expressアプリケーションの作成
const app = express();

// ポート番号
const PORT = 3000;

// 商品データの配列
const items = [
    { id: 1, name: 'Ojosama Item 1' },
    { id: 2, name: 'Ojosama Item 2' },
    { id: 3, name: 'Ojosama Item 3' }
];

// GETリクエストへの応答
app.get('/api/items', (req, res) => {
    res.json(items);
});

// HTTPサーバの起動
app.listen(PORT, () => {
    console.log(`Server is running at http://localhost:${PORT}`);
});
