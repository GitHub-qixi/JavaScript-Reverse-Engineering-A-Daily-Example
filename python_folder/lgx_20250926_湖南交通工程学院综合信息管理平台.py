# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20250926_湖南交通工程学院综合信息管理平台.py
@Author  ：lgx
@Date    ：2025/9/26 17:24 
@Desc    ：对母校下手
"""

import requests
import ddddocr

headers = {
    'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    'Accept-Language': "zh-CN,zh;q=0.9",
    'Cache-Control': "no-cache",
    'Origin': "https://oa.hnjt.edu.cn",
    'Pragma': "no-cache",
    'Referer': "https://oa.hnjt.edu.cn/wui/index.html",
    'X-Requested-With': "XMLHttpRequest"
}

session = requests.session()
session.headers.update( headers)
ocr = ddddocr.DdddOcr(show_ad=False)

def get_validate_key(loginid):
    url = "https://oa.hnjt.edu.cn/api/hrm/login/getLoginForm"

    payload = {
        'loginid': loginid,
        'langid': "7",
        '': ""
    }

    response = session.post(url, data=payload)

    return response.json()

def get_rsa_key():

    url = "https://oa.hnjt.edu.cn/rsa/weaver.rsa.GetRsaInfo?ts=1759108971104"

    response = session.get(url)

    return response.json()

def get_captcha(key):

    params = {
        'seriesnum_': '0',
        'validateCodeKey': key,
    }

    response = session.get(
        'https://oa.hnjt.edu.cn/weaver/weaver.file.MakeValidateCode',
        params=params,
    )

    ocr_result = ocr.classification(response.content)
    print(ocr_result)
    return ocr_result



def login():

    validate_key = get_validate_key("13036719985")
    rsa_key = get_rsa_key()
    data = {
        "data":[rsa_key],
        "username": "13012451234",
        "password": "123456"
    }
    # 获取加密数据
    encrypt_data = requests.post(url="http://localhost:3000/hnjtgc", json=data)

    # 获取验证码
    captcha = get_captcha(validate_key["loginSetting"]['validateCodeKey'])
    url = "https://oa.hnjt.edu.cn/api/hrm/login/checkLogin"

    payload = {
        'islanguid': "7",
        'loginid': encrypt_data.json()["username"],
        'userpassword': encrypt_data.json()['password'],
        'dynamicPassword': "",
        'tokenAuthKey': "",
        'validatecode': captcha,
        'validateCodeKey': validate_key["loginSetting"]['validateCodeKey'],
        'logintype': "1",
        'messages': "",
        'isie': "false",
        '': ""
    }


    response = session.post(url, data=payload)

    print(response.text)

if __name__ == '__main__':
    login()
