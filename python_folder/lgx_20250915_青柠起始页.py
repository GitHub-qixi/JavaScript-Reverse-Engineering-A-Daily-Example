# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20250915_青柠起始页.py
@Author  ：lgx
@Date    ：2025/9/15 16:41 
@Desc    ：这个属于需要建立一个node.js服务的，因为目前这个扣出的js代码有很多文件，一个一个合并为一个文件不如直接将每个文件另存，由于每个都是一个文件，不好加载到python再执行js，后面需要添加为一个nodejs服务，
这个nodejs服务初步想法就是开放一个接口，我请求特定路径下的代码后运行，并返回结果。
"""

import requests

cookies = {
    'tmpuid': '34d391a0.0139.4095.b60b.e8024121604c',
}

headers = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'cache-control': 'no-cache',
    'content-type': 'application/json',
    'origin': 'https://account.retiehe.com',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://account.retiehe.com/',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',

}

json_data = {
    'appName': 'limestart',
    'code': '',
    'encrypted': 'BBY7JohPrNop6S5TVF+GG46hPl3ME4YDWpbNa0BgsFLzODngfA2JJGNV1hAVAEG56yzl/VPLdoMScQlUUq/wtKJM3+bo3vKshuRgpr86MMSBDokP/AxDzC/Lv7AVpfhMJTDzFD7rmNRVHGPAEgYuaS6ZBlwyl0NP2wm/1nKKfPc=',
    'referrer': 'https://www.limestart.cn/',
    'user': '13023568956',
}

response = requests.post('https://api.retiehe.com/backend/account-v2/session', cookies=cookies, headers=headers, json=json_data)

print(response.text)
