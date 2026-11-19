const express = require('express');

// Expressアプリケーションの作成
const app = express();

// ポート番号
const PORT = 3000;

// 商品データ
const items = [
    { id: 1, name: 'Ojosama Item 1' },
    { id: 2, name: 'Ojosama Item 2' },
    { id: 3, name: 'Ojosama Item 3' }
];

// パスパラメータを利用したGET API
app.get('/api/items/:id', (req, res) => {

    // URLからIDを取得
    const id = Number(req.params.id);

    // IDに一致するデータを検索
    const item = items.find(item => item.id === id);

    // データが存在しない場合
    if (!item) {
        return res.status(404).json({
            error: 'Item not found'
        });
    }

    // 該当するデータを返す
    res.json(item);
});

// HTTPサーバの起動
app.listen(PORT, () => {
    console.log(`Server is running at http://localhost:${PORT}`);
});
