
const express = require('express');

// Expressアプリケーションの作成
const app = express();

// ポート番号
const PORT = 3000;

// GETリクエストへの応答
app.get('/api/greet', (req, res) => {

    // クエリパラメータからnameを取得
    const name = req.query.name;

    // nameの有無によってメッセージを変更
    if (name) {
        res.json({
            message: `Hello, ${name}!`
        });
    } else {
        res.json({
            message: 'Hello!'
        });
    }
});

// HTTPサーバの起動
app.listen(PORT, () => {
    console.log(`Server is running at http://localhost:${PORT}`);
});
