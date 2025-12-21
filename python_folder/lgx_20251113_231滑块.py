# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20251113_231滑块.py
@Author  ：lgx
@Date    ：2025/11/13 9:55 
@Desc    ：
"""
import json
import time
import math
import requests
import random
import demjson3
from requests.utils import dict_from_cookiejar
from loguru import logger
from playwright.sync_api import sync_playwright
import time

# 全局复用浏览器（启动一次，多次调用）
browser = None
encrypt_function = None

def init_browser():
    """初始化浏览器和加密函数（只执行一次）"""
    global browser, encrypt_function
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.1688.com/")

    # 读取并注入加密JS，提前定义加密函数（避免每次调用都注入）
    with open("../js_folder/lgx_20251113_231滑块_n.js", "r", encoding="utf-8") as f:
        encrypt_js = f.read()
    # 提前暴露加密函数到page上下文
    page.evaluate(f"%s; window.encrypt = getUA;" % encrypt_js)
    return page

def get_encrypted_data_fast() -> str:
    """复用浏览器，快速调用加密函数"""
    global browser, encrypt_function
    if not browser:
        page = init_browser()
    else:
        page = browser.contexts[0].pages[0]  # 获取已打开的页面

    return page.evaluate("window.getUA()")
def get_capcha():
    url = "https://detail.1688.com/offer/968826079688.html"

    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        'Accept': "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        'Accept-Language': "zh-CN,zh;q=0.9,en;q=0.8",
        'Cache-Control': "no-cache",
        'Pragma': "no-cache",
        'Sec-Fetch-Dest': "document",
        'Sec-Fetch-Mode': "navigate",
        'Sec-Fetch-Site': "none",
        'Sec-Fetch-User': "?1",
        'Upgrade-Insecure-Requests': "1",
        'sec-ch-ua': "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
        'sec-ch-ua-mobile': "?0",
        'sec-ch-ua-platform': "\"Windows\"",
        'Cookie': ""
    }

    response = requests.get(url, headers=headers)

    text = response.text
    start = text.find("window._config_ = ") + len("window._config_ = ")
    end = text.find("};", start) + 1  # 找到结尾的 `];`
    json_str = text[start:end].strip()
    data = demjson3.decode(json_str)
    return data


def get_bx_pp(data):
    """
    wasm运行
    :return:
    """
    encrypt_pw = requests.post(url="http://localhost:3000/231", data=data)
    logger.info(f"成功获取bx-pp:{encrypt_pw.text}")
    return encrypt_pw.text

def get_bx_et():
    et_list = ["gvSnjF9qGw8QtwF9WGtQ8grOwM4tdHtW1_nJw3dz7CR12wd8Ru2ksL0ra0WyZ_f91BQ8FJTPsppEzbRy4hlwHKuETTSJUgf6YU_pwBdkqT10BSEYD96BVHPYMohNMNqWDDkEwQlZ73ple-d5q96BV3ktarQNdujq6kKe4_-w7KpJ4D8PaCuw1L9rTLoUIRA6Fpoe82JabLpjT3-PaOyMFCJe4e5PQxwb8BsPbGPR-VTy9_JVjpYHgO4j40vEDeO2jCizgGvnGIWes0oygOHfuOXLtm69ATfDH6EZxsXVUitd28gwOGvctUjTeVvOkO_ypGySJCCCQMLNY8HvCa51qHKmUkWMxBYVYFDUdsWGUZLGX-rXxHRFyH6-nWBGx6BCjTHr7HxdSEjH0oGewNBcqLj7Nlfc3TSXvgeS7BsMUgRq7q7DV09aeGuSPeJ6IIeF_80vIDd7ER2iu8TeCpOYIR0SPeJ6IIegIqrW8d9BM",
               'nosgn']
    return et_list[0]

def get_bx_ua():
    """
    调用playwright注入代码运行
    :return:
    """
    bx_ua = get_encrypted_data_fast()
    logger.info(f"成功得到bx-ua:{bx_ua}")
    return bx_ua

def decrypt(data):
    # 获取slidedata
    slidedata = {
        "a": data['NCAPPKEY'],
        "t": data['NCTOKENSTR'],
        "n": get_bx_ua(),
        # 后面固定
        "p": "{\"ncbtn\":\"17|456.20001220703125|41.60000228881836|29.600000381469727|456.20001220703125|485.800012588501|17|58.60000228881836\",\"umidToken\":\"T2gASFglrpps18F_cL8Uzyb4QJm9UKINWwl8jwzpdvAx6c_FYKylbk3cV9Kxn-ZnoJE=\",\"ncSessionID\":\"63ff71cb76c\",\"et\":1}",
        "scene": "register",
        "asyn": 0,
        "lang": "cn",
        "v": 1
    }

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "accept-language": "zh-CN,zh;q=0.9",
        "bx-pp": get_bx_pp(data=data['pp']),
        "bx_et": get_bx_et(),
        "cache-control": "no-cache",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://detail.1688.com/offer/975203499296.html",
        'Cookie': "arms_uid=352f46b9-40e4-4ead-83fd-30a78acd711a; cna=btDOIWN2Iz0CAd9oU85uTtIc; tfstk=gbtrj1DTX0nPxx1RrnsE0XAtOlIRVMl1ZH1CKpvhF_fo9YBhYQOc-TX3x-Y2tIQ5ZgML8kJFM8VhKkXDn96TrkXuqEyeBISBTpHRK6AHT6TSlc9JeMIn1BosfLClgIHW86XnKtXGUx6kRV6beMIn1fabxanNvQRJ1JOknxWCdzXHt_bm39XOxub3qrVcMsj3qTq3nsX1CuqlxBvm39CctMbktiDVpxFft1ZVQaDAEW-iYWy6X1vlgkqaBT7kacC0xkxVUK5MEyE3xnWPznWYDjh5PevOW3tZYoIWQEjcQhcL86tWCHscYmPGG3p6WNK-IR1DVpxON3cbV_xJuF_eyfz9_gRFS3b4KkvVYUsVnhDQWstVNBxPoAZNRix1SgYjkb_C4ORH2QyUxCvXC3QvYfPc9U6OmO-i9y5BVdtCmGjriWBDKatpzW4FrtBV1xk451K1Feud9B4LJaLA31M-eyUdrtBV1xk4JyQRDt5seYC.."
    }
    url = "https://detail.1688.com/offer/page/detail.htm/_____tmd_____/slide?"
    params = {
        "slidedata": json.dumps(slidedata,separators=(',', ':')),
        "x5secdata": data['SECDATA'],
        "ppt": 2, # window._config_.ppt = Math.floor(C - s)s = Date.now()var C = Date.now()很明显就是计算bx-pp的耗时再向上取整就是ppt的值知道原理就行了，没啥用，固定值就行
        "_rand": "PEEMQY8q9K1rADv8LNrx9wKJ97PVSyavm-mCuckGaUnMiefBqNfLJHzvFke3kTIa5VRZaseEv8qhzynJjV7QytYDBWUL6LXayaGGiy3Ia_CUw3Go",
        "ts": math.ceil(time.time() * 1000),
        "v":  str(random.random()).replace(".","")
    }
    logger.info(f"请求参数params =》》 {params}")
    response = requests.get(url, headers=headers, params=params,verify=False)

    logger.info(response.text)
    cookie_sec5 = dict_from_cookiejar(response.cookies)
    logger.info(f"成功获取sec-cookie为：{cookie_sec5}")
    return cookie_sec5


if __name__ == '__main__':
    data = get_capcha()
    result = decrypt(data)
    logger.info(result)
