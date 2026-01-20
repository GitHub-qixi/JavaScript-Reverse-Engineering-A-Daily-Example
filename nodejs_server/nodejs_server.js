const express = require('express');
const app = express();
const port = 3000;

// 按需加载模块的函数
const loadModule = (modulePath) => {
    // 清除缓存，确保每次都是最新版本的模块
    delete require.cache[require.resolve(modulePath)];
    return require(modulePath);
};

// 解析请求体
app.use(express.json()); // 支持JSON格式的请求体
app.use(express.urlencoded({ extended: true })); // 支持表单数据

// 异步方法
// app.post('/zf', async (req, res) => {
//     try {
//         // 获取POST请求体参数
//         const params = req.body;
//         console.log(params)
//         // 执行逆向逻辑
//         const result = await lgx_zf(params);
//         console.log(result)
//         // 返回结果
//         res.send(result);
//     } catch (error) {
//         res.status(500).json({error: error.message});
//     }
// })

// 同步方式 - 按需加载
app.post('/zf', (req, res) => {
    try {
        // 按需加载模块
        const lgx_zf = loadModule('../js_folder/lgx_20250909_zf');

        // 获取POST请求体参数
        const params = req.body;
        console.log(params)
        // 执行逆向逻辑
        const result = lgx_zf(params);
        console.log(result)
        // 返回结果
        res.send(result);
    } catch (error) {
        res.status(500).json({error: error.message});
    }
});
//
//
// app.post('/231', async (req, res) => {
//     try {
//         // 按需加载模块
//         const lgx_231 = loadModule('../js_folder/lgx_20251113_231滑块');
//
//         // 获取POST请求体参数
//         const params = req.body;
//         console.log(params)
//         // 执行逆向逻辑
//         const result = await lgx_231(params);
//         console.log(result)
//         // 返回结果
//         res.send(result);
//     } catch (error) {
//         res.status(500).json({error: error.message});
//     }
// });

// app.post('/500d', (req, res) => {
//     try {
//         // 按需加载模块
//         const lgx_500dHandler = loadModule('../js_folder/lgx_20250924_500d');
//
//         // 获取POST请求体参数
//         const params = req.body;
//         console.log(params)
//         // 执行逆向逻辑
//         const result = {"pw": lgx_500dHandler(params['modulus'], params['exponent'])}
//         // 返回结果
//         res.json(result);
//     } catch (error) {
//         res.status(500).json({error: error.message});
//     }
// });
//
// app.post('/hnjtgc', (req, res) => {
//     try {
//         // 按需加载模块
//         const lgx_hnjtgc = loadModule('../js_folder/lgx_20250929_湖南交通工程学院登录');
//
//         // 获取POST请求体参数
//         const params = req.body;
//         console.log(params);
//         // 执行逆向逻辑
//         const result = lgx_hnjtgc(params['data'][0],params['username'], params['password']);
//         // 返回结果
//         res.json(result);
//     } catch (error) {
//         res.status(500).json({error: error.message});
//     }
// });
//
// app.post('/1haodian', (req, res) => {
//     try {
//         // 按需加载模块
//         const lgx_1haodian = loadModule('../js_folder/lgx_20250925_1号店登录');
//
//         // 获取POST请求体参数
//         const params = req.body;
//         console.log(params);
//         // 执行逆向逻辑
//         const result = lgx_1haodian(params['username'], params['password']);
//         // 返回结果
//         res(result);
//     } catch (error) {
//         res.status(500).json({error: error.message});
//     }
// });


// 启动服务
app.listen(port, () => {
  console.log(`服务已启动: http://localhost:${port}`);
  console.log('可用路由:');
  console.log('  POST / 500d - 执行500d逆向逻辑');
});