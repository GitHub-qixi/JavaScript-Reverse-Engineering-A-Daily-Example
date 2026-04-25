const fetch = (...args) => import('node-fetch').then(({ default: fetch }) => fetch(...args));

async function loginProcess() {
    const options = {
        method: 'POST',
        headers: {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
            'Accept': 'text/plain, */*; q=0.01',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Cache-Control': 'no-cache',
            'Content-Length': '0',
            'Origin': 'https://jwgl.xaut.edu.cn',
            'Pragma': 'no-cache',
            'Referer': 'https://jwgl.xaut.edu.cn/Logon.do?method=logon',
            'Sec-Fetch-Dest': 'empty',
            'Sec-Fetch-Mode': 'cors',
            'Sec-Fetch-Site': 'same-origin',
            'X-Requested-With': 'XMLHttpRequest',
            'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'Cookie': 'bzb_njw=81AFFCAC15B66BC16AED56618A84251D; X-LB=2.24.eb72d892.1f90'
        }
    };

    try {
        // 第一步：获取加密所需的 scode 和 sxh
        const response = await fetch('https://jwgl.xaut.edu.cn/Logon.do?method=logon&flag=sess', options);
        const dataStr = await response.text();
        console.log("获取到的数据:", dataStr);

        var scode = dataStr.split("#")[0];
        var sxh = dataStr.split("#")[1];
        
        userAccount = "12345"
        userPassword = "12345"
        var code = userAccount + "%%%" + userPassword;
        var encoded = "";
        
        for (var i = 0; i < code.length; i++) {
            if (i < 20) {
                encoded = encoded + code.substring(i, i + 1) + scode.substring(0, parseInt(sxh.substring(i, i + 1)));
                scode = scode.substring(parseInt(sxh.substring(i, i + 1)), scode.length);
            } else {
                encoded = encoded + code.substring(i, code.length);
                i = code.length;
            }
        }
        console.log("加密字符是：", encoded)

        // 第二步：构造登录请求数据
        const data = new URLSearchParams();
        data.append('userAccount', userAccount);
        data.append('userPassword', '');
        data.append('encoded', encoded);

        const options2 = {
            method: 'POST',
            headers: {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
                'Content-Type': 'application/x-www-form-urlencoded',
                'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
                'Cache-Control': 'no-cache',
                'Origin': 'https://jwgl.xaut.edu.cn',
                'Pragma': 'no-cache',
                'Referer': 'https://jwgl.xaut.edu.cn/Logon.do?method=logon',
                'Sec-Fetch-Dest': 'document',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-Site': 'same-origin',
                'Upgrade-Insecure-Requests': '1',
                'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-platform': '"Windows"',
                'Cookie': 'bzb_njw=81AFFCAC15B66BC16AED56618A84251D; X-LB=2.24.eb72d892.1f90'
            },
            body: data
        };

        // 第三步：发送登录请求
        const loginResponse = await fetch('https://jwgl.xaut.edu.cn/Logon.do?method=logon', options2);
        const loginResult = await loginResponse.text();
        console.log("登录结果:", loginResult);
        
    } catch (error) {
        console.log('error', error);
    }
}

// 执行整个流程
loginProcess();