# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20250910_qidian.py
@Author  ：lgx
@Date    ：2025/9/10 9:57 
@Desc    ：起点阅读登录,未过验证码 ,可以参考文章：https://www.52pojie.cn/thread-1521480-1-1.html
"""
import demjson3
import requests
import execjs
from lxml import html
from loguru import logger
from PIL import Image
import ddddocr

session = requests.session()


def get_public_moudule():
    response = session.get(url='https://passport.qidian.com/')
    tree = html.fromstring(response.text)
    text = tree.xpath('//div[@class="login-area-wrap cf"]/script[last()]/text()')[0]
    start = text.find("LoginV1.init(") + len("LoginV1.init(")
    end = text.find(");", start)  # 找到结尾的 `];`
    json_str = text[start:end].strip()
    data = demjson3.decode(json_str)

    return data.get('modulus')


def login():
    with open("../js_folder/lgx_20250910_qidian.js", encoding="utf-8") as f:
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
        'username': '13036719985',
        'password': js.call("main", get_public_moudule()),
        'code': '',
        'method': 'LoginV1.loginCallback',
        'sessionkey': '',
        'format': 'jsonp',
        '_': '1757466216475',
    }

    response = session.get('https://ptlogin.yuewen.com/login/login', params=params, cookies=cookies, headers=headers)
    return response.text


# def get_sess():
#     headers = {
#         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
#         "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
#         "Cache-Control": "no-cache",
#         "Pragma": "no-cache",
#         "Referer": "https://passport.yuewen.com/",
#         "Sec-Fetch-Dest": "script",
#         "Sec-Fetch-Mode": "no-cors",
#         "Sec-Fetch-Site": "cross-site",
#         "Sec-Fetch-Storage-Access": "active",
#         "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
#         "sec-ch-ua-mobile": "?0",
#         "sec-ch-ua-platform": "\"Windows\""
#     }
#     url = "https://turing.captcha.qcloud.com/cap_union_prehandle"
#     params = {
#         "aid": "1600000770",
#         "protocol": "https",
#         "accver": "1",
#         "showtype": "popup",
#         "ua": "TW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzE0Mi4wLjAuMCBTYWZhcmkvNTM3LjM2",
#         "noheader": "1",
#         "fb": "1",
#         "aged": "0",
#         "enableAged": "0",
#         "enableDarkMode": "0",
#         "grayscale": "1",
#         "clientype": "2",
#         "cap_cd": "",
#         "uid": "",
#         "lang": "zh-cn",
#         "entry_url": "https://passport.yuewen.com/",
#         "elder_captcha": "0",
#         "js": "/tcaptcha-frame.41053d6b.js",
#         "login_appid": "",
#         "wb": "1",
#         "subsid": "1",
#         "callback": "_aq_930380",
#         "sess": ""
#     }
#     response = session.get(url, headers=headers, params=params)
#     text = response.text
#     start = text.find("_aq_91885(") + len("_aq_91885(")
#     end = text.find(")", start)  # 找到结尾的 `];`
#     json_str = text[start:end].strip()
#     data = demjson3.decode(json_str)
#
#     return data


def get_captche_url():
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Cache-Control": "no-cache",
        "Pragma": "no-cache",
        "Referer": "https://passport.yuewen.com/",
        "Sec-Fetch-Dest": "script",
        "Sec-Fetch-Mode": "no-cors",
        "Sec-Fetch-Site": "cross-site",
        "Sec-Fetch-Storage-Access": "active",
        "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\""
    }
    url = "https://turing.captcha.qcloud.com/cap_union_prehandle"
    params = {
        "aid": "1600000770",
        "protocol": "https",
        "accver": "1",
        "showtype": "popup",
        "ua": "TW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzE0Mi4wLjAuMCBTYWZhcmkvNTM3LjM2",
        "noheader": "1",
        "fb": "1",
        "aged": "0",
        "enableAged": "0",
        "enableDarkMode": "0",
        "grayscale": "1",
        "clientype": "2",
        "cap_cd": "",
        "uid": "",
        "lang": "zh-cn",
        "entry_url": "https://passport.yuewen.com/yuewen.html",
        "elder_captcha": "0",
        "js": "/tcaptcha-frame.41053d6b.js",
        "login_appid": "",
        "wb": "1",
        "subsid": "1",
        "callback": "_aq_91885",
        "sess": ""
    }
    response = session.get(url, headers=headers, params=params)
    text = response.text
    start = text.find("_aq_91885(") + len("_aq_91885(")
    end = text.find(")", start)  # 找到结尾的 `];`
    json_str = text[start:end].strip()
    data = demjson3.decode(json_str)

    return data


def download_img(data):
    # ["data"]["dyn_show_info"]["bg_elem_cfg"]["img_url"]
    img_url = data.get('data').get('dyn_show_info').get('bg_elem_cfg').get('img_url')
    # ["data"]["dyn_show_info"]["sprite_url"]
    slide_img_url = f"https://turing.captcha.qcloud.com{data.get('data').get('dyn_show_info').get('sprite_url')}"
    bg_img_url = f"https://turing.captcha.qcloud.com{img_url}"
    with open("slide.jpg", "wb") as f:
        f.write(session.get(slide_img_url).content)
    with open("bg.jpg", "wb") as f:
        f.write(session.get(bg_img_url).content)
    logger.info("图片已下载并保存为bg.jpg")


def recognize_captche(slide, bg):
    with open(bg, "rb") as f:
        bg_img = f.read()
    # 1. 打开图片
    img = Image.open(slide)  # 替换为你的图片路径

    # 2. 确定滑块的裁剪区域（需根据实际图片调整坐标）
    # 格式：(左, 上, 右, 下)，示例数值需根据你的图片实际位置修改
    # 可以用画图工具打开图片，鼠标移动到滑块边缘看坐标
    crop_box = (128, 450, 350, 650)  # 假设滑块在这个区域，需自行调整

    # 3. 裁剪并保存滑块
    slider = img.crop(crop_box)
    slider = slider.convert("RGB")
    slider.save("slider_only.jpg")
    logger.info("滑块已单独保存为 slider_only.jpg")

    with open("slider_only.jpg", "rb") as f:
        slide_img = f.read()

    ocr = ddddocr.DdddOcr(show_ad=False)
    result = ocr.slide_match(slide_img, bg_img, simple_target=True)

    logger.info(f"验证码识别结果：{result}")
    return result


def post_captche():
    headers = {
        'accept': '*/*',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'cache-control': 'no-cache',
        'pragma': 'no-cache',
        'referer': 'https://passport.yuewen.com/',
        'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'script',
        'sec-fetch-mode': 'no-cors',
        'sec-fetch-site': 'same-site',
        'sec-fetch-storage-access': 'active',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
        # 'cookie': 'ywbackurl_10=https%3A%2F%2Fwww.qidian.com%2FloginSuccess%3Fsurl%3Dhttps%253A%252F%252Fwww.qidian.com%252F',
    }

    response = session.get(
        'https://ptlogin.yuewen.com/login/checkcode?callback=jQuery112405580421099071011_1765251113377&appId=10&areaId=1&source=&returnurl=https%3A%2F%2Fwww.qidian.com%2FloginSuccess%3Fsurl%3Dhttps%253A%252F%252Fwww.qidian.com%252F&version=&imei=&qimei=&target=iframe&ticket=1&autotime=30&jumpdm=yuewen&ajaxdm=yuewen&auto=0&sdkversion=&sig=tr03j_-kNSmOMfME-dTb9vWgqojsZ-CN3yiiQqo_x_i1Z6CMM8QVUwgz6hU5nsWf8SqM4D82C7oHpgPHdsV5HSK-rLGs1r5G95-tv-deGp8YD2S6nxacpxz4zmC6PBQhJe4SpvOB9YI3atk*&code=%40nTM&ywtoken=PcnKrOeMnklW3o3y1%2BQIfDLgUYLdleLWFPQhqMMN7rM%3D&sessionkey=8174eae4642a49b1b05ecce394f475bet02949811&username=13036719985&password=333cd1efb0207af901b7976f7821b9441829317d6abbff1a90cc2a536cf3a12fd5e45b8838c27826bd57ba26f0fc384c8692353b6a739ee74f4fd70b50f7815cdafb14f049638f02706cd880e7159519a923f2bcd9849b383a071d8159dd961d4513c72a7833f47b860e2e48ef598227bb4ca15efb9eff7e896b06b56e33af0f&logintype=23&method=LoginV1.slideVerifyCodeLoginCallback&format=jsonp&_=1765251113386',
        cookies=cookies,
        headers=headers,
    )


def post_login():
    import requests

    cookies = {
        'ywbackurl_10': 'https%3A%2F%2Fwww.qidian.com%2FloginSuccess%3Fsurl%3Dhttps%253A%252F%252Fwww.qidian.com%252F',
    }

    headers = {
        'accept': '*/*',
        'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8',
        'cache-control': 'no-cache',
        'pragma': 'no-cache',
        'referer': 'https://passport.yuewen.com/',
        'sec-ch-ua': '"Chromium";v="142", "Google Chrome";v="142", "Not_A Brand";v="99"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'sec-fetch-dest': 'script',
        'sec-fetch-mode': 'no-cors',
        'sec-fetch-site': 'same-site',
        'sec-fetch-storage-access': 'active',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
        # 'cookie': 'ywbackurl_10=https%3A%2F%2Fwww.qidian.com%2FloginSuccess%3Fsurl%3Dhttps%253A%252F%252Fwww.qidian.com%252F',
    }

    response = session.get(
        'https://ptlogin.yuewen.com/login/checkcode?callback=jQuery112405580421099071011_1765251113377&appId=10&areaId=1&source=&returnurl=https%3A%2F%2Fwww.qidian.com%2FloginSuccess%3Fsurl%3Dhttps%253A%252F%252Fwww.qidian.com%252F&version=&imei=&qimei=&target=iframe&ticket=1&autotime=30&jumpdm=yuewen&ajaxdm=yuewen&auto=0&sdkversion=&sig=tr03j_-kNSmOMfME-dTb9vWgqojsZ-CN3yiiQqo_x_i1Z6CMM8QVUwgz6hU5nsWf8SqM4D82C7oHpgPHdsV5HSK-rLGs1r5G95-tv-deGp8YD2S6nxacpxz4zmC6PBQhJe4SpvOB9YI3atk*&code=%40nTM&ywtoken=PcnKrOeMnklW3o3y1%2BQIfDLgUYLdleLWFPQhqMMN7rM%3D&sessionkey=8174eae4642a49b1b05ecce394f475bet02949811&username=13036719985&password=333cd1efb0207af901b7976f7821b9441829317d6abbff1a90cc2a536cf3a12fd5e45b8838c27826bd57ba26f0fc384c8692353b6a739ee74f4fd70b50f7815cdafb14f049638f02706cd880e7159519a923f2bcd9849b383a071d8159dd961d4513c72a7833f47b860e2e48ef598227bb4ca15efb9eff7e896b06b56e33af0f&logintype=23&method=LoginV1.slideVerifyCodeLoginCallback&format=jsonp&_=1765251113386',
        cookies=cookies,
        headers=headers,
    )


def pass_captcha():
    # 获取验证码
    data = get_captche_url()
    # 下载验证码
    download_img(data)
    # 识别验证码
    recognize_captche("slide.jpg", "bg.jpg")
    # 发包
    post_captche()
    # 接着发送登录包
    post_login()


def first_page():
    url = "https://www.qidian.com/"

    response = session.get(url)

    print(response.text)


if __name__ == '__main__':
    print(login())
    pass_captcha()
