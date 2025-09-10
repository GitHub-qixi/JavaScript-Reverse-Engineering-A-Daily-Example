# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20250910_qidian.py
@Author  ：lgx
@Date    ：2025/9/10 9:57 
@Desc    ：起点阅读登录,未过验证码
"""
import demjson3
import requests
import execjs
from lxml import html

def get_public_moudule():
    response = requests.get(url='https://passport.qidian.com/')
    tree = html.fromstring(response.text)
    text = tree.xpath('//div[@class="login-area-wrap cf"]/script[last()]/text()')[0]
    start = text.find("LoginV1.init(") + len("LoginV1.init(")
    end = text.find(");", start) # 找到结尾的 `];`
    json_str = text[start:end].strip()
    data = demjson3.decode(json_str)

    return data.get('modulus')


def login():

    with open("../js_floder/lgx_20250910_qidian.js", encoding="utf-8") as f:
        js = execjs.compile(f.read())

    cookies = {
        'ywbackurl_10': 'https%3A%2F%2Fmy.qidian.com%2F',
    }

    headers = {
        'accept': '*/*',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'cache-control': 'no-cache',
        'pragma': 'no-cache',
        'referer': 'https://passport.qidian.com/',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
    }

    params = {
        'callback': 'jQuery112403466428849644899_1757466216466',
        'appId': '10',
        'areaId': '1',
        'source': '',
        'returnurl': 'https://my.qidian.com/',
        'version': '',
        'imei': '',
        'qimei': '',
        'target': 'top',
        'ticket': '0',
        'autotime': '30',
        'jumpdm': 'qidian',
        'ajaxdm': '',
        'auto': '1',
        'sdkversion': '',
        'ywtoken': 'PcnKrOeMnklW3o3y1+QIfB50YeYDnMTwn+b8X8I/q8A=',
        'username': '13023568956',
        'password': js.call("main",get_public_moudule()),
        'code': '',
        'method': 'LoginV1.loginCallback',
        'sessionkey': '',
        'format': 'jsonp',
        '_': '1757466216475',
    }

    response = requests.get('https://ptlogin.yuewen.com/login/login', params=params, cookies=cookies, headers=headers)
    return response.text

if __name__ == '__main__':
    print(login())
