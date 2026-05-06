const fetch = (...args) => import('node-fetch').then(({ default: fetch }) => fetch(...args));
const fs = require('fs');
const path = require('path');

/**
 * 获取混淆的js
 * @returns 混淆js源代码
 */
async function get_js(){
    const options = {
    method: 'GET',
    headers: {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
        'Accept': 'application/json, text/javascript, */*; q=0.01',
        'Accept-Encoding': 'gzip, deflate, br, zstd',
        'sec-ch-ua-platform': '"Windows"',
        'x-requested-with': 'XMLHttpRequest',
        'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
        'sec-ch-ua-mobile': '?0',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-mode': 'cors',
        'sec-fetch-dest': 'empty',
        'referer': 'https://match.yuanrenxue.cn/match/2',
        'accept-language': 'zh-CN,zh;q=0.9',
        'priority': 'u=1, i',
        'Cookie': 'Hm_lvt_f80b2b389f44bbfb3bfe1704817d44e0=1777262453,1777272766,1777546424,1778031332; HMACCOUNT=B7075EED4CD078AF; sessionid=pc0sgh6733htu3d8o6uaj0k3mv54e5wm; Hm_lpvt_f80b2b389f44bbfb3bfe1704817d44e0=1778031500; m=6e9277d79d08299c1ea4d6d1033f499e|1778031676002'
    }
    };

    const response = await fetch('https://match.yuanrenxue.cn/api/question/2?page=4&pageSize=10&kw=', options);
    const source_code = await response.text();
    return source_code;
}

// 执行函数并输出结果
get_js().then(result => {
    console.log(result);
    try {
        // 使用 __dirname 获取当前脚本所在目录
        const outputPath = path.join(__dirname, 'source_code.js');
        fs.writeFileSync(outputPath, JSON.parse(result)['data'], 'utf8');
        console.log('源代码已保存到:', outputPath);
    } catch (writeError) {
        console.error('文件保存失败:', writeError);
    }
}).catch(error => {
    console.error('请求失败:', error);
});

