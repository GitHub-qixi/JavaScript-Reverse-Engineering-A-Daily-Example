# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20251113_231滑块.py
@Author  ：lgx
@Date    ：2025/11/13 9:55 
@Desc    ：
"""
import time

import requests
import demjson3
from requests.utils import dict_from_cookiejar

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


def get_bx_pp():
    pass

def get_bx_et():
    return 'nosgn'

def get_bx_ua():
    pass

def decrypt(data):
    # 获取slidedata
    slidedata = {
        "a": data['NCAPPKEY'],
        "t": data['NCTOKENSTR'],
        "n": "n值就是bx-ua，231数字开头",
        # 后面固定
        "p": "{\"ncbtn\":\"258.5|583|42|30|583|613|258.5|300.5\",\"umidToken\":\"T2gAJrJBe_bIE-p31wTiP6uLArmOCNO-yLaHS3ocjevmWMzEBQwW_TWcBnBL9UdDdcs=\",\"ncSessionID\":\"5e701e83a8b2\",\"et\":\"1\"}",
        "scene": "register",
        "asyn": 0,
        "lang": "cn",
        "v": 1
    }

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "accept-language": "zh-CN,zh;q=0.9",
        "bx-pp": "78623a34326131333030376438643530663134303436616363396565386561376666313a307c307c617c313736323933383836333534347c6d64357c7177656173647a7863677c317c317c7c614b566a416b6856497842616f524d717c303a614b566a416b6856497842616f524d713a303a6637323532306535303961366466303035643230643064346130356332383739346563303761626633366365353162386630386130303734366164346638613739633661336633323036316261313233373030373339336562346663336638323a307c59307856483146655a486b616348305a4b68744a646d6450534370575347494e4a78394c51556f595645456554426f3d7c38443262496472676742494341586a454f706837644f4545",
        "bx_et": "g1w-bAVuiZbuMde-mu5cteNzLLI0esqzkzr6K20kOrUY7Pph4743MxitVeGCzY2Lkragt7cnFtTjjD0BF2O5hjiojXan-ujp4-U9KLbPak9KKv_GSOXg4QkEdN0YzA2DzDnwR9mWNIMrx0b2D4Xg4uke2esgGOXKqWwqF2aINj9jYq9SAygWhinIxUOBFysADDm9d09SdEMjfDDIRyMCDogqvvi7RvMTkw3XV2vLa04LZcS9fht_H0h-Jp0vpmykIbu1I4vHK4n-wQqSkp9QHWMYzTg5_n0EE4ro2yWwUYGL_kmLyTp7Jly4kma1pd070lVia81HIfHoyX272aBLDJ3-18GvxdqtdDaI9S79I0HuMfe8aM8bVP081YrHXaqx6ShZcjtpNYVgjJl_FTLZofoLrq41CKHjOg-7IReTuF0txQsADBRENmJsMCFKW6Mngm3G29deTjSqDVjADBRENmoxSgQJTBlV0",
        "cache-control": "no-cache",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://detail.1688.com/offer/975203499296.html",
    }
    url = "https://detail.1688.com/offer/page/detail.htm/_____tmd_____/slide"
    params = {
        "slidedata": slidedata,
        "x5secdata": data['SECDATA'],
        "ppt": "6", # window._config_.ppt = Math.floor(C - s)s = Date.now()var C = Date.now()很明显就是计算bx-pp的耗时再向上取整就是ppt的值知道原理就行了，没啥用，固定值就行
        "_rand": "empty",
        "ts": math.ceil(time.time() * 1000),
        "v":  "0" + str(random.randint(10**15, 10**16 - 1))
    }
    response = requests.get(url, headers=headers, params=params)

    print(response.text)
    return dict_from_cookiejar(response.cookies)


if __name__ == '__main__':
    data = get_capcha()
    result = decrypt(data)
    print(result)
