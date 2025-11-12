const express = require('express');
const app = express();
const port = 3000;

// 导入处理函数
const lgx_500dHandler = require('../js_folder/lgx_20250924_500d');
const lgx_1haodian = require('../js_folder/lgx_20250925_1号店登录');
const lgx_36ke = require('../js_folder/lgx_20251106_36氪');
// const weiboHandler = require('./handlers/weibo');

// 解析请求体
app.use(express.json()); // 支持JSON格式的请求体
app.use(express.urlencoded({ extended: true })); // 支持表单数据

app.post('/500d', (req, res) => {
    try {
        // 获取POST请求体参数
        const params = req.body;
        console.log(params)
        // 执行逆向逻辑
        const result = {"pw": lgx_500dHandler(params['modulus'], params['exponent'])}
        // 返回结果
        res.json(result);
    } catch (error) {
        res.status(500).json({error: error.message});
    }
});

app.post('/1haodian', (req, res) => {
    try {
        // 获取POST请求体参数
        const params = req.body;
        console.log(params);
        // 执行逆向逻辑
        const result = lgx_1haodian(params['username'], params['password']);
        // 返回结果
        res.send(result);
    } catch (error) {
        res.status(500).json({error: error.message});
    }
});

app.post('/36ke', (req, res) => {
    try {
        // 获取POST请求体参数
        const params = req.body;
        console.log(params);
        // 执行逆向逻辑
        const result = lgx_36ke(params['mobileNo'], params['pw']);
        // 返回结果
        res.send(result);
    } catch (error) {
        res.status(500).json({error: error.message});
    }
});


// 微博逆向处理路由
// app.get('/weibo', async (req, res) => {
//   try {
//     const params = req.query;
//     const result = await weiboHandler(params);
//     res.json(result);
//   } catch (error) {
//     res.status(500).json({ error: error.message });
//   }
// });

// 启动服务
app.listen(port, () => {
  console.log(`服务已启动: http://localhost:${port}`);
  console.log('可用路由:');
  console.log('  POST / 500d - 执行500d逆向逻辑');
});