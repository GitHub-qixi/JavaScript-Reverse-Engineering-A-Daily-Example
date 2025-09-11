# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20250911_新锦成教育.py
@Author  ：lgx
@Date    ：2025/9/11 9:10 
@Desc    ：
"""

import requests
import json
import hashlib


def md5_encode(text):
    # 创建一个md5对象
    md5_obj = hashlib.md5()

    # 更新对象内容（注意：需要传入字节类型）
    md5_obj.update(text.encode('utf-8'))

    # 获取十六进制的哈希值
    return md5_obj.hexdigest()

def login():

    url = "http://passport.njcedu.com/rest/v1/UserService/SSOLogin"

    payload = {
        "strLoginId": "12356895689",
        "strPassword": md5_encode("123456"),
        "lSchoolId": 0,
        "lEduId": 0
    }

    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
        'Accept': "application/json, text/plain, */*",
        'Accept-Language': "zh-CN,zh;q=0.9,en;q=0.8",
        'Cache-Control': "no-cache",
        'Content-Type': "application/json;charset=UTF-8",
        'Origin': "http://passport.njcedu.com",
        'Pragma': "no-cache",
        'Proxy-Connection': "keep-alive",
        'Referer': "http://passport.njcedu.com/"
    }

    response = requests.post(url, data=json.dumps(payload), headers=headers)

    return response.text



if __name__ == '__main__':
    print(login())
