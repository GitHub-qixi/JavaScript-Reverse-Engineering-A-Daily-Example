# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20251203_审批局.py
@Author  ：lgx
@Date    ：2025/12/3 09:45 
@Desc    ：
"""

import requests

url = "https://credit.hd.gov.cn/zx_website/website/sgs/xzxkfr?version=1.0&appId=27IGtFrNFDc&signType=SM2&encryptType=SM4&nonceStr=6a52cac030e141a5acaafc619311142a&timestamp=1764725917898&queryContent=9fddaea4b85fba73279b9f7cededb6ee31244ee277cc8ef5d7df2e4ad5afd7b9&sign=67007246940569569588853706427725773737720490346027155196174290463090838619702,92955362762733592303984487619759508164872437691969791482235040066485713251553"

headers = {
  'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
  'Accept': "application/json, text/plain, */*",
  'Accept-Language': "zh-CN,zh;q=0.9,en;q=0.8",
  'C-GATEWAY-QUERY-ENCRYPT': "1",
  'Cache-Control': "no-cache",
  'Pragma': "no-cache",
  'Referer': "https://credit.hd.gov.cn/xyxxgs/",
  'Sec-Fetch-Dest': "empty",
  'Sec-Fetch-Mode': "cors",
  'Sec-Fetch-Site': "same-origin",
  'sec-ch-ua': "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
  'sec-ch-ua-mobile': "?0",
  'sec-ch-ua-platform': "\"Windows\"",
  'x-gateway-body': "blob",
  'Cookie': "_gscu_2016493642=647258065lpjvt14; _gscbrs_2016493642=1; _gscs_2016493642=64725806ddlfnz14|pv:1"
}

response = requests.get(url, headers=headers,stream=True)

