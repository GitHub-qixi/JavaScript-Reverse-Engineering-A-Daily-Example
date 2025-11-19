# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20251017_广交会login.py
@Author  ：lgx
@Date    ：2025/10/20 10:37 
@Desc    ：
"""

import requests
import json
session = requests.session()

def get_trace():
    url = "https://v-cdp.cantonfair.org.cn/v/events/trace"

    payload = "{\"appkey\":\"a91ad985ac1e39b25b23a22176c19974\",\"data\":\"JTdCJTIydHlwZSUyMiUzQSUyMnRyYWNrJTIyJTJDJTIycWlkJTIyJTNBJTIyMzgwNjYxMDE3NDQ2NzA3JTIyJTJDJTIydGltZSUyMiUzQTE3NjEwNDAwMTA1MjQlMkMlMjJ0aW1lX2ZyZWUlMjIlM0FmYWxzZSUyQyUyMnByb3BlcnRpZXMlMjIlM0ElN0IlMjIlMjRzZGtfdmVyc2lvbiUyMiUzQSUyMjEuMi4wJTIyJTJDJTIyJTI0cGFnZV9pZCUyMiUzQSUyMmw2bzZoMy5zazQ2cW0ubWgwZHI0bHglMjIlMkMlMjIlMjRzZGtfdHlwZSUyMiUzQSUyMmpzc2RrJTIyJTJDJTIyJTI0dGl0bGUlMjIlM0ElMjIlRTglQjQlQTYlRTUlOEYlQjclRTclOTklQkIlRTUlQkQlOTUtJUU3JUFDJUFDMTM4JUU1JUIxJThBJUU1JUI5JUJGJUU0JUJBJUE0JUU0JUJDJTlBJTIyJTJDJTIyJTI0cmVmZXJyZXIlMjIlM0ElMjJodHRwcyUzQSUyRiUyRnd3dy5jYW50b25mYWlyLm9yZy5jbiUyRnpoLUNOJTJGbG9naW4lMkZtYWxsJTJGaW5kZXglM0ZyZWRpcmVjdF91cmklM0RodHRwcyUzQSUyRiUyRnd3dy5jYW50b25mYWlyLm9yZy5jbiUyRnpoLUNOJTIyJTJDJTIyJTI0bGF0ZXN0X3NlYXJjaF9lbmdpbmUlMjIlM0ElMjIlRTglQjAlQjclRTYlQUQlOEMlMjIlMkMlMjIlMjR1cmwlMjIlM0ElMjJodHRwcyUzQSUyRiUyRnd3dy5jYW50b25mYWlyLm9yZy5jbiUyRnpoLUNOJTJGbG9naW4lMkZtYWxsJTJGaW5kZXglM0ZyZWRpcmVjdF91cmklM0RodHRwcyUzQSUyRiUyRnd3dy5jYW50b25mYWlyLm9yZy5jbiUyRnpoLUNOJTI2dHlwZSUzRGJ1eWVyJTIzJTJGbG9naW4tcHJlJTIyJTJDJTIyJTI0aXNfZmlyc3RfZGF5JTIyJTNBdHJ1ZSUyQyUyMm1lbWJlcl9pZCUyMiUzQSUyMiUyMiUyQyUyMnRlbmFudF9pZCUyMiUzQSUyMjQ2MTEwMDc1NDU3MzIxNzc5MiUyMiUyQyUyMmluZHVzdHJ5U2l0ZUlkJTIyJTNBJTIyNDYxMTEwOTY3ODMzNTM4NTYwJTIyJTJDJTIycm9sZV90eXBlJTIyJTNBbnVsbCUyQyUyMnBlcmlvZCUyMiUzQTEzMiUyQyUyMmlzX2xvZ2luX3N0YXR1cyUyMiUzQWZhbHNlJTJDJTIycGxhdGZvcm0lMjIlM0ElMjJQQyUyMiUyQyUyMmNvbXBhbnlfc3RhdHVzJTIyJTNBJTIyJTIyJTJDJTIybG9naW5fc3RhdHVzJTIyJTNBJTIyJUU2JUFEJUEzJUU1JUI4JUI4JUU3JTk5JUJCJUU1JUJEJTk1JTIyJTJDJTIybG9naW5fdHlwZSUyMiUzQSUyMiVFNSVBRiU4NiVFNyVBMCU4MSVFNyU5OSVCQiVFNSVCRCU5NSUyMiU3RCUyQyUyMmV2ZW50JTIyJTNBJTIybG9naW5fcGFnZXZpZXclMjIlN0Q=\",\"ext\":1,\"kfuin\":2852199300}"

    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        'accept-language': "zh-CN,zh;q=0.9,en;q=0.8",
        'cache-control': "no-cache",
        'content-type': "text/plain;charset=UTF-8",
        'origin': "https://www.cantonfair.org.cn",
        'pragma': "no-cache",
        'priority': "u=4, i",
        'referer': "https://www.cantonfair.org.cn/",
        'sec-ch-ua': "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
        'sec-ch-ua-mobile': "?0",
        'sec-ch-ua-platform': "\"Windows\"",
        'sec-fetch-dest': "empty",
        'sec-fetch-mode': "no-cors",
        'sec-fetch-site': "same-site",
        'Cookie': "_fbp=fb.2.1761017444566.97783077117009662; _qddaz=QD.380661017446707; _gcl_au=1.1.1356762100.1761017529; _gid=GA1.3.1109504265.1761017530; _scid=F7upQ2twqbp4ewi54YfnME7AZcV8gfEr; _ym_uid=1761017530552401257; _ym_d=1761017530; _ym_isad=2; _tt_enable_cookie=1; _ttp=01K82D61EDWP0YZZSQDX52E1MS_.tt.2; _clck=dajv2e%5E2%5Eg0c%5E0%5E2120; _ScCbts=%5B%5D; _sctr=1%7C1760976000000; _cl_b_cus_de_uid=FUEQOBBBCBFJS0LGDO8LJRLFAMPN4HG0; _pin_unauth=dWlkPVpERmxNREZpTWpVdFlUTXdNUzAwWkdNMkxXRXlaR0V0TjJWaVpHSmlPR0k1T1RaaQ; _clsk=1hzlsgz%5E1761034505108%5E1%5E0%5Ei.clarity.ms%2Fcollect; _dc_gtm_UA-72565007-1=1; _ga=GA1.1.673855016.1761017530; _ym_visorc=w; _scid_r=PjupQ2twqbp4ewi54YfnME7AZcV8gfErrH_0jA; _uetsid=868ae3d0ae2e11f0af2d730a063c9c37; _uetvid=868b2760ae2e11f0b19e27a6c2f19b82; ttcsid_C8JHEL4O0T91FSTH19IG=1761039972711::UGFNOeFw_UTS15k-IGJQ.4.1761039974271.0; ttcsid_CCQGC13C77U6NJS8L1L0=1761039972713::IfYPjrrUwHx1PQT11GPw.4.1761039974271.0; ttcsid_CCR4VB3C77U6NJS8M79G=1761039972714::yohZtYJBD0aixWypix_3.4.1761039974271.0; ttcsid_CFKR5F3C77U6J4U0B8DG=1761039972717::vIF3xRxBBFKwuEXMniqz.4.1761039974271.0; ttcsid_CRP77C3C77UECGAB9CVG=1761039972718::Nx9eNx1kF9yADUGNqRua.4.1761039974271.0; ttcsid=1761039972713::n4cv3JmHyuUk8iLu2e1Y.4.1761039974272.0; ttcsid_CFKQU03C77U208RTOGIG=1761039972715::lPRQdtCfBsPTxlVEbyQx.4.1761039974273.0; _ga_6RQF89EZGL=GS2.1.s1761039972$o11$g0$t1761039974$j58$l0$h0"
    }

    response = session.post(url, data=payload, headers=headers)

    print(response.text)

def get_e():
    url = "https://www.cantonfair.org.cn/api/auth/login/passwd/nonce"

    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        'Accept': "application/json, text/plain, */*",
        'Accept-Encoding': "gzip, deflate, br, zstd",
        'sec-ch-ua-platform': "\"Windows\"",
        'accept-language': "zh-CN",
        'sec-ch-ua': "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
        'x-user-lan': "zh-CN",
        'x-requested-with': "XMLHttpRequest",
        'referer': "https://www.cantonfair.org.cn/zh-CN/login/mall/index?redirect_uri=https%3A%2F%2Fwww.cantonfair.org.cn%2F&type=buyer",
        'priority': "u=1, i"
    }

    response = session.get(url, headers=headers)

    return response.json()

def get_account():
    url = "https://www.cantonfair.org.cn/public/api/o2oOverseaBuyer/getDomesticMember"

    payload = {
        "userName": "18670929635"
    }

    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        'Accept': "application/json, text/plain, */*",
        'Accept-Encoding': "gzip, deflate, br, zstd",
        'Content-Type': "application/json",
        'sec-ch-ua-platform': "\"Windows\"",
        'accept-language': "zh-CN",
        'sec-ch-ua': "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
        'x-user-lan': "zh-CN",
        'x-requested-with': "XMLHttpRequest",
        'origin': "https://www.cantonfair.org.cn",
        'referer': "https://www.cantonfair.org.cn/zh-CN/login/mall/index?redirect_uri=https%3A%2F%2Fwww.cantonfair.org.cn%2F&type=buyer",
        'priority': "u=1, i"
    }

    response = session.post(url, data=json.dumps(payload), headers=headers)

    return response.json()

def get_waterid_publickey():

    url = "https://www.cantonfair.org.cn/b2b/api/env"

    response = session.get(url)

    return response.json()

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
import base64

def rsa_encrypt(data: str, public_key_pem: str) -> str:
    """
    使用RSA公钥加密数据（PKCS#1 v1.5）
    :param data: 明文字符串
    :param public_key_pem: PEM格式的公钥字符串
    :return: Base64编码的密文
    """
    # 加载公钥
    key = RSA.import_key(public_key_pem)

    # 创建密码器（使用PKCS1 v1.5填充）
    cipher = PKCS1_v1_5.new(key)

    # 加密（注意：data 需为 bytes）
    encrypted_bytes = cipher.encrypt(data.encode('utf-8'))

    # Base64编码返回
    return base64.b64encode(encrypted_bytes).decode('utf-8')


def login(pw,waterid):


    url = "https://www.cantonfair.org.cn/api/auth/login/passwd?redirect_uri=https://www.cantonfair.org.cn/&authCategory=BUYER&authCategoryLimit=true&authTenantId=461100754573217792"

    payload = {
        "username": "18670929635",
        "password": pw,
        "waterAppId": waterid
    }

    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        'Accept': "application/json, text/plain, */*",
        'Accept-Encoding': "gzip, deflate, br, zstd",
        'Content-Type': "application/json",
        'sec-ch-ua-platform': "\"Windows\"",
        'accept-language': "zh-CN",
        'sec-ch-ua': "\"Google Chrome\";v=\"141\", \"Not?A_Brand\";v=\"8\", \"Chromium\";v=\"141\"",
        'x-user-lan': "zh-CN",
        'sec-ch-ua-mobile': "?0",
        'x-requested-with': "XMLHttpRequest",
        'origin': "https://www.cantonfair.org.cn",
        'sec-fetch-site': "same-origin",
        'sec-fetch-mode': "cors",
        'sec-fetch-dest': "empty",
        'referer': "https://www.cantonfair.org.cn/zh-CN/login/mall/index?redirect_uri=https%3A%2F%2Fwww.cantonfair.org.cn%2F&type=buyer",
        'priority': "u=1, i"
    }

    response = requests.post(url, data=json.dumps(payload), headers=headers)

    print(response.text)

if __name__ == '__main__':
    # ================== 调用示例 ==================

    data = 'xiaoke9833..'
    modulus = '010001'  # 实际上这个值在公钥中已包含，不需要单独传
    public_key = '''-----BEGIN PUBLIC KEY-----
    MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAs13njOVrL1Yob1PHe9cP
    jyxFHPnvKDS1IRxNlqV+5X/7vOFKV1lcI8l/4tH3Vu/PzBcNMSA6TR/9r3rSTkAS
    WdJrA+O5SI8Q0IhVp6l2H8po0qTthCefWmG5DaKAd2H+BxDm6SCqLaZ4bI06ykf1
    akhHWKjqgha46RYb6WsIuN817lO9zvJBlKgrYE/WRtC7qz8F+aTntrhAbZ/qUwQd
    5++pXg7wWu6OaqDmJq5Th87GsSB6ol+X+Vyhpo/s0tcObMumF2Pkjd2UexAaq1e4
    hkjUyJe3dfkRIZhib3IZ0GNT0EySClEvJTRzjiKWFxTJQ4pusrWMmVreDoH0EFlk
    fQIDAQAB
    -----END PUBLIC KEY-----'''
    # 防水墙信息
    waterid_publickey = get_waterid_publickey()

    trace_information = get_trace()
    # 先验证账户正确性
    account = get_account()
    # 获取e值
    e = get_e()['v']

    # 使用e值加密
    data = rsa_encrypt(e + "|" + data, waterid_publickey['authRpubkey'])
    # 登录
    login(data,waterid_publickey['waterAppId'])


