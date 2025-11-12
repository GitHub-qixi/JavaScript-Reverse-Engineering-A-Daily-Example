# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example
@File ：lgx_20251106_拍拍贷.py
@Author ：liuguoxi
@Date ：2025/11/6 20:06
@Desc : 添加描述
"""

import requests
import ddddocr
import json

session = requests.Session()

def get_img():
    url = "https://passport.ppdai.com/api/passport/codeService/img?appid=1000002866"

    payload = {
        "extraInfo": {
            "CookieValue": "",
            "FlashValue": "",
            "FpCode": "",
            "_ppdaiWaterMark": "",
            "FromUrl": "",
            "UniqueId": "",
            "UserAgent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
            "sourceId": None,
            "serial_no": "f7bcc9a3-403b-42e3-bd5b-a1a087e5045c",
            "currentUrl": "https://account.ppdai.com/pc/login?returnUrl=https://tz.ppdai.com/account/indexV2",
            "ppdSearchEngineUrl": None
        },
        "level": 10005
    }

    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36",
        'Accept-Language': "zh-CN,zh;q=0.9",
        'Cache-Control': "no-cache",
        'Content-Type': "application/json;charset=UTF-8",
        'Origin': "https://account.ppdai.com",
        'Pragma': "no-cache",
        'Referer': "https://account.ppdai.com/",
    }

    response = session.post(url, data=json.dumps(payload), headers=headers)

    return response.json()
def download_img_and_see(data):
    img_url = data.get('data').get('url')
    response = session.get(img_url)
    if response.status_code == 200:
        with open("captcha.jpg", "wb") as f:
            f.write(response.content)
        print("图片已下载并保存为 captcha.jpg")
    else:
        raise Exception(f"无法下载图片，状态码：{response.status_code}")

    # 使用 ddddocr 识别
    ocr = ddddocr.DdddOcr(show_ad=False)  # show_ad=False 关闭广告提示
    with open("captcha.jpg", "rb") as f:
        image_bytes = f.read()
    result = ocr.classification(image_bytes)

    print("识别结果:", result)

if __name__ == '__main__':
    # 提取图片信息
    data = get_img()
    # 验证图片
    download_img_and_see(data)



