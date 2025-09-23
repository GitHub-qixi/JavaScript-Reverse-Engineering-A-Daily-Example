const express = require('express');
const vm = require('vm');
const bodyParser = require('body-parser');

const app = express();
const port = 8000;

// 中间件配置
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// 执行沙箱环境配置
const sandbox = {
    console: console,
    Math: Math,
    Date: Date,
    require: null,  // 禁止外部模块加载
    process: null,  // 隐藏进程信息
    global: null    // 隐藏全局对象
};

// API 接口
app.post('/execute', (req, res) => {
    try {
        const { code, input } = req.body;

        // 创建沙箱上下文
        const script = new vm.Script(code);
        const context = vm.createContext(sandbox);

        // 设置执行超时（单位：毫秒）
        const timeout = 5000;
        const timer = setTimeout(() => {
            throw new Error('执行超时');
        }, timeout);

        // 执行代码
        const result = script.runInContext(context);
        clearTimeout(timer);

        res.json({
            success: true,
            result: result,
            error: null
        });

    } catch (error) {
        console.error('[执行错误]', error);
        res.status(500).json({
            success: false,
            result: null,
            error: error.message || '未知错误'
        });
    }
});

// 启动服务
app.listen(port, () => {
    console.log(`服务已启动，监听端口：${port}`);
    console.log('请求示例：');
    console.log('POST /execute');
    console.log('Body: { "code": "1+1", "input": null }');
});