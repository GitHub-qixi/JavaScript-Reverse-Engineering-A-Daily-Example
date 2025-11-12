# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example
@File ：lgx_20251106_36氪.py
@Author ：liuguoxi
@Date ：2025/11/6 22:08
@Desc : 添加描述
"""

import requests
import json
from loguru import logger
data = {
  "mobileNo":"13036719985",
  "pw":"123456"
}
encrypt_pw = requests.post(url="http://localhost:3000/36ke", data=data)
url = "https://gateway.36kr.com/api/mus/login/byMobilePassword"

payload = {
  "krtoken": "",
  "partner_id": "web",
  "timestamp": 1762438394683,
  "param": {
    "countryCode": "86",
    "mobileNo": encrypt_pw.json()["mobileNo"],
    "password": encrypt_pw.json()["pw"]
  }
}

headers = {
  'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
  'Content-Type': "application/json",
  'Accept-Language': "zh-CN,zh;q=0.9",
  'Cache-Control': "no-cache",
  'Origin': "https://36kr.com",
  'Pragma': "no-cache",
  'Referer': "https://36kr.com/",
  'Sec-Fetch-Dest': "empty",
  'Sec-Fetch-Mode': "cors",
  'Sec-Fetch-Site': "same-site",
  'sec-ch-ua': "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
  'sec-ch-ua-mobile': "?0",
  'sec-ch-ua-platform': "\"Windows\"",
  # 'Cookie': "sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%221987005a9e68ba-0c871714851658-26011151-1327104-1987005a9e75b5%22%2C%22%24device_id%22%3A%221987005a9e68ba-0c871714851658-26011151-1327104-1987005a9e75b5%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E8%87%AA%E7%84%B6%E6%90%9C%E7%B4%A2%E6%B5%81%E9%87%8F%22%2C%22%24latest_referrer%22%3A%22https%3A%2F%2Fcn.bing.com%2F%22%2C%22%24latest_referrer_host%22%3A%22cn.bing.com%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC%22%7D%7D; Hm_lvt_1684191ccae0314c6254306a8333d090=1762434644; HMACCOUNT=AAECD22B03895DA8; Hm_lvt_713123c60a0e86982326bae1a51083e1=1762434644; Hm_lpvt_713123c60a0e86982326bae1a51083e1=1762436333; Hm_lpvt_1684191ccae0314c6254306a8333d090=1762436333; tfstk=gm9KNsbXQV0hGL4UvUciZAxWdFmiifxFKe-bEab3NFLOViXhq3geyLQ1d_RhrwbRe38xjqDmnH-FU9gmoxYe3Ts13yw5Nzj11iWRA8zTC1tFUTgMJAT1RH8hCtZcNTiOCgIQOTs5VAiOqgw5Fw1755sf5a6WPat_1isbOg17dPiO4N_5FTT5CcIl5a65FUtsn_qdrk_8eB5XKQergkH-edId9aelf8Q9I-fGlHbTFq9Ov87XANe7FZsx3h-9x2e2j9-JkiYnCJLvc39VKLmz1wJODeCJI0VOjIxwNMvs4WbM8h9h1piumGRW7LBhHuMBX9QdGp1TAD8XX3Oc6dmj39BCRQXeqo3HXpLHYdKuV56dKCCvptM4RaAMDLIJU4k9kntW39vo45_eBgszgKvxSfzckgVIXcFza6sawxwgBhD_VtSOocVga75GbGQmXcFza6sNXZmiI7PPsG5.."
}

response = requests.post(url, data=json.dumps(payload), headers=headers)

logger.info(response.text)
