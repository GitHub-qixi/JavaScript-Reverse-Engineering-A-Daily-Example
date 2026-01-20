# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20260115_234水果.py
@Author  ：lgx
@Date    ：2026/1/15 16:12 
@Desc    ：
"""
import json
import math
import requests
import random
import demjson3
from requests.utils import dict_from_cookiejar
from loguru import logger
from playwright.sync_api import sync_playwright
import time
from urllib.parse import quote

# 全局复用浏览器（启动一次，多次调用）
browser = None
encrypt_function = None

def init_browser():
    """初始化浏览器和加密函数（只执行一次）"""
    global browser, encrypt_function
    p = sync_playwright().start()
    browser = p.chromium.launch(
        executable_path="C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",  # Windows 示例
        headless=False,  # 显示浏览器窗口（True 为无头模式）
        args=[
            "--start-maximized",  # 启动时最大化窗口（可选）
            # "--user-data-dir=C:\\Users\\你的用户名\\AppData\\Local\\Google\\Chrome\\User Data",  # 复用本地用户数据（登录状态、缓存等）
        ]
    )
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

def get_punish(punish_dat: str) -> str:
    response = requests.get(punish_dat.get('url'),verify=False)
    text = response.text
    start = text.find("window._config_ = ") + len("window._config_ = ")
    end = text.find("};", start) + 1  # 找到结尾的 `];`
    json_str = text[start:end].strip()
    data = demjson3.decode(json_str)
    return data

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
        'Referer':"https://www.1688.com/_____tmd_____/punishTextFetch?x5secdata=xg76bb6d32b10f3b0aja3c7abc75e20d607803f8bee733f738801762998969a1732647551a1750343195abaac2an2212618459073a33b0d26496e1deddc1b0c6cbfd45f803f7e__bx__www.1688.com%3A443&language=cn&action=captcha&v=0017859140331702328",
        'Cookie': ""
    }

    response = requests.get(url, headers=headers,verify=False)

    text = response.text
    start = text.find("window._config_ = ") + len("window._config_ = ")
    end = text.find("};", start) + 1  # 找到结尾的 `];`
    json_str = text[start:end].strip()
    data = demjson3.decode(json_str)
    logger.info(f"响应为：{response.text}")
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
    return et_list[1]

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
        # "n": "234!5jXeKVjjeeP4RjQJYeWg6M4M48zJRd8FTTr55qiMD9dRMylkWqC85uYz1neN/6upfW8Zcj7oEfhiWqVtg59eNJCXNnjGyEvqkuj0sor/gX7EveuksvS5yrrIOquoZEvNpv5du3SoxJ06fs7THZqsBjm2RDROcMxE1297WtHNSTP/o1+3jjA0upYRKweM2CkcDtQ1bvB1EvW8vEcL1lN1aEWGLb5swh4XBCf8EOuuLRSRbhPEWwAhWXA4zycWkq+KewP4YSGjxdXupY3TMygE1nuugRu799UzBpu1s1zk5eUAI39lZdShGpiY1ajtFGd+rO3Zn3UH9AJ7hwN+OUcOCdeImgU5OQJNirLZZ3wH9idThpoZnkp/cAjenL5cQCyN7scZn3UH924pl7uZnks/c24HeIoHOQYNhstZZ3wd9iJTCP2ZQkkwgsXH+lodOQ5Nhs5lZHHd9iyoCvr+8Lp/csr3ePtHQQVmCr2ZZ3UH3sdHPV45Oauvgs5TZ3oHQQLihxWZZ06dQQIhhLZZQks/cs47VsJOftDxhx4TZ3UH9BdoTPCZQGkwFsLWe9o73CVQvQqZf3pC9AJThLoZQkpvcs5zbTQ4w8Nr/agBSLUH9AJ7hIZZqfqBc247nZodLV4s4fJ6ePkwdwVqss91BDPrtjXvaAmMWz5RHdrQXKlf+ZkSPjtTAE/SajN2fTmzDNcY2xY98phaJFxbU4tTVOg9aFrk+matOJlmKUoAirqwdQnp2e4+PjfyeZNAWRmqtqvqEwEUPrhpW7ORUHDEGzcb57eG4pCT+NvyE1J1SjqAmjqSpWItFuciE1rGfHGuO0cTKbmkyub1zzxBukr5AcO4F1j1/9gHXBjR48cga/Jdsi70WS3aS41p1HPxo/jnc6pjaZugkFiFyAqX9p1Fh9iIrBWdZOtYSM+plIeCU0aZj3nXfLGOrQNMB4D5Oa2mGefEFkv1yeKRW26l4BlEc8Zlr5U+G7XITQ31vrD6oPDrnbcKQI/EhpoZWi1pmRi3igf7ikwSkGqWn7uyUcju+ajxy02rmrEgumer3oIwiKRAOakhabJjeqTnNzvKoRxB5/18aJ9ozlHo+VGn133YOsvsgJFEyQzxIGh2Pzk4xtILxrkU8mlmi/sb2S9R+EXU4ilddfHxHzcuBtENSuzSNvZ3uBmb/gPjCfZoJFgwYkv7mb67jFijbIS0HzTA7Rk/NO9OLzHxDcq2B9u/O14r3i7y4l/TJGUkYDDoPErXWykcq7RLNA8Yg5zfk9SrrXHPQI/ljHuPIvdzXqGJwkV3M5zO03VE4aUlki1Uhqg/z3vtwVo1qzg/GBQSlKQtIgZ3x5J81WUtao+r/KaJlTeKu5+V8rFrXxuV16sXqiuMGwMt2MmaszhtF0KMqN29IuwB14ouKxmqVUiR+d9LHfBRC7OudwU1Lk6AL8HwuoW3VAGnFttaH7bbqj8YODV3Sc9AvOjLQhG6u0H5efizH80YVfFbr59veeWOIPK+Nd8ykfxQtrjRbRL3Ee+d5M53GZnyW8BVASi3psYrDB4hkoKOf8+kiSMQaMf++Hr/7/jpOeXnlDesiLf5dPFyXaRBCtp5YJn7wjwMLiWu",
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
        'Cookie': "arms_uid=95cee4e4-baf6-46a3-bc11-de193e4f8ea7; cna=A1HmIf0kgUgCAXjEOphS8AaQ; tfstk=gWtZj2O__cnwyP1OSHsqY0zrrFSOfil5sn1fnKvcC1fiMABc0COhoOX0mJYeiBQ1sGMYuoJV9rqcsZVh-tW0mrb0jey2eBSXgKHOnsADgsTsR099BiImNEoSVdEqjcN2uPqmnyXAIv6gAakDTiImNbaQmNnPDCl9fGRMKvWfhPXDi1bnLtX5mlb0jyVh96j0jlX0-yX1ho2gSIvnLtChiibMiMDFHbrBIKqFFNDLZYIb9lTh7_vGTuJpYO0la0C3moxFQp5kIrE0mHWN7H5JAoE55EvRyh9x0kI6UejhFdnaYgvGUC1BZ0qFxp9HGaLKMu_pTn7JjNemZ_bV_exG8-qDpM5V8ERZ_PCM5B7RKw2q29O5tdKM8xFHIQ1Nj9bIqYJhoetOyhG3bgYJCGTDM4adbKYGYgrzM92cqnLair7Gp95SLvz5w36surHlxrUA-gBFNA6_krQGp95SLvzYkwfdL_M1C"
    }
    # url = "https://detail.1688.com/offer/page/detail.htm/_____tmd_____/slide?"
    # params = {
    #     # "slidedata": quote(json.dumps(slidedata,separators=(',', ':'))),
    #     "slidedata": "%7B%22a%22%3A%22X82Y__0e1748d45e9398849fd9ba9e6eb0c705%22%2C%22t%22%3A%225e45a5c42e78747ab1d8b0862720862f%22%2C%22n%22%3A%22234%5Cu00215RheKIGdeeP4qJc2HJWkfdUk48zJRd8FTTr55qiMD9dRMylkWqLMkxzSszHHnCISgMTJ1x5S3lHIkmzL5HZ%2BEz%2BGDJAImkTDC4M0qzRyLvhBrP79xXZWR8q%2FtFziTYKYooAHWlw08%2BJIjKEHkqGm%2Bbx0fZNsfVmUUnI7GBezVmU24PrmaPGK9ii6JxLV%2FTy9ZTsx3DhlSBs2kdlPJcCxhkr4JxCTp%2BOFVpM5Q%2FmwjFRVwcwYAPtHEETx68jjQy%2BtiIfMeYeFoZTSn%2BCT3X1ULcqn47HcXEt1nFYiJno5iSFQtC4o986%2BUsnZn3UH9AJ7hwF%2BObcOCd2kE8UfOC6NirLZZ3wH9idThpoZnkp%2FcAjenL5cQCyN7scZn3UH924pl7uZOLs%2Fc24HVIoHOQ4NhstZZ3wd9iJTCP2ZQkkPgsNHjlodOQrNhs5lZH%2Bd9iy0CPv%2B83p%2FcsrYevtHQQVmCrkZZ3UH3sJHPJa5Oakvgs5TZ3oHQQLihxWZZ0ZDP0lahLZZQks%2Fcs47VsJOftDxhx4TZ3UH9BHeo5wZQcuizxMdjWm61myWfs%2BZwLpz9AJThLoZQkpvcs5obEmWsGN%2F%2FSP%2FarC29Ad7hIZZQpPNB2r7nZodQCS8ewhwu2J%2BeQkwaAmClBtRb%2BPSajVvg3hpN1qpww9xXovk68%2FA4L4cbSvBaJCua3FSJIVGlx%2FEOJuAKGUrPLa%2BJqvBEPOadvbMe03DpdttimkwHoOhePWAWBP20J5fR9NSm1IbkbU%2BPTOpt7DpfLyzNFrx5eYwO34aT1sScAgBaNg9aF%2FOf6SENmcStPEurEmMYIkRfd8wFfcIFCDNQPV5JJs%2Bf%2BhfvqfjRaXwYNX%2FL2wCccYfuOBQ58WM5zdMwW%2FdzEvdfmlQ86G5L9rR3vGSvcAXJo1RlTJBnzSvtEURywyL7qzs9h3%2BMjRc8oKxOmLgM6JZ5KCZJcxGpKWJNBNr6xGqACHegdoWx%2BuDQKBgdMf7zQrRUA9pgF51YDsNh%2BYFGO1B%2BV6UUx%2FcTPSthrr8QIECqC4tWbrZiOgUU2K0cs05EJ7cEPJZXlCvdGlEnsTdmW7cujZ5AHPz1TH1%2F3gJdQnEyrRnu70o9SfLmJ0O8fhhXBkuR1%2BJyiZUDgaD7VBhi2joIO%2F7FXzlZ1S%2FJK8mdWMcmxEiDcioSdGvpa3zNEjzJarntEga8SvzZPnvNU8hu1Ut6T72cM%2BWvlvRRcOzjcZjkMpYxiju97jXlFBSJeGy%2FKZO6Uo1nWqWB8d1Mp4twvtDnUiCIHx3RhC4J8Sh8ttuSkecX2xyy404hmG4%2F69K%2FhaMlSC7stiLcdCOJGkIEsjhf4jfYN%2FJmL0bFKBkbyKafwV1Z91syeR8E1dJEAh1fZXOpx7BLBIldn%2Bja%2BIGDtVyTmMt%2BxEILcobLt1i9%2BCFD%2ByagUYhA7cMeRaHCY9pRVpbHmyxBBb5xdzRSJbZuI5fOYAknnHOn3aM3Efzs1CvT%2B260EhRWFy3vaalupBXioy1xitir2yGq2BQlWq9Z499DjEPq9KUbGqeEGQhFGkmMIjbz8oJVqdVTnthBBLZJXJkwX%2FjWSu5bZXp7TsbNhr5UKtuSwvwskP7F2JubI4B8WV%3D%22%2C%22p%22%3A%22%7B%5C%22ncbtn%5C%22%3A%5C%2274.5%7C594%7C42%7C30%7C594%7C624%7C74.5%7C116.5%5C%22%2C%5C%22umidToken%5C%22%3A%5C%22T2gA67VXORHP53YX57PB0GdJPYH1PC07b8WaYgRpSYmRLo8yJfqVbheV8ON9Vl_B7NM%3D%5C%22%2C%5C%22ncSessionID%5C%22%3A%5C%22895d446683a%5C%22%2C%5C%22et%5C%22%3A%5C%221%5C%22%7D%22%2C%22scene%22%3A%22register%22%2C%22asyn%22%3A0%2C%22lang%22%3A%22cn%22%2C%22v%22%3A1%7D",
    #     "x5secdata": data['SECDATA'],
    #     "ppt": 4, # window._config_.ppt = Math.floor(C - s)s = Date.now()var C = Date.now()很明显就是计算bx-pp的耗时再向上取整就是ppt的值知道原理就行了，没啥用，固定值就行
    #     "_rand": "tbYEWRJLJF_PALyoIfPxaqKPIw6S4R2GMGbY_8dwQPkhDqh0KKlE0zT-cLbnySD6MDuhzYvC0XO3WfnPkIMh2O2BR-cgyQ8-gnjWzKoOZZqMeq_n",
    #     "ts": math.ceil(time.time() * 1000),
    #     "v":  str(random.random()).replace(".","")
    # }
    # logger.info(f"请求参数params =》》 {params}")
    # response = requests.get(url, headers=headers, params=params,verify=False)
    # 后续不使用param分离方式了，有编码问题
    url = f"https://detail.1688.com/offer/page/detail.htm/_____tmd_____/slide?slidedata={quote(json.dumps(slidedata,separators=(',', ':')))}x5secdata={data['SECDATA']}&ppt=4&_rand=tbYEWRJLJF_PALyoIfPxaqKPIw6S4R2GMGbY_8dwQPkhDqh0KKlE0zT-cLbnySD6MDuhzYvC0XO3WfnPkIMh2O2BR-cgyQ8-gnjWzKoOZZqMeq_n&landscape=1&ts={math.ceil(time.time() * 1000)}&v={str(random.random()).replace('.','')}"
    response = requests.get(url,headers=headers,verify=False)
    logger.info(response.text)
    cookie_sec5 = dict_from_cookiejar(response.cookies)
    logger.info(f"成功获取sec-cookie为：{cookie_sec5}")
    return cookie_sec5


if __name__ == '__main__':
    punish_url = get_capcha()
    data = get_punish(punish_url)
    result = decrypt(data)
    logger.info(result)

