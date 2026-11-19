
const express = require('express');

// Expressアプリケーションの作成
const app = express();

// ポート番号
const PORT = 3000;

// GETリクエストへの応答
app.get('/', (req, res) => {
    res.send('Hello, API!');
});

// HTTPサーバの起動
app.listen(PORT, () => {
    console.log(`Server is running at http://localhost:${PORT}`);
});
