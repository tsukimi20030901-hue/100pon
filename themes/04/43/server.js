const express = require('express');

// Expressアプリケーションの作成
const app = express();

// ポート番号
const PORT = 3000;

// JSONを解析するミドルウェア
app.use(express.json());

// POSTリクエストへの応答
app.post('/api/echo', (req, res) => {

    // 受け取ったJSONデータをそのまま返す
    res.json(req.body);

});

// HTTPサーバの起動
app.listen(PORT, () => {
    console.log(`Server is running at http://localhost:${PORT}`);
});
