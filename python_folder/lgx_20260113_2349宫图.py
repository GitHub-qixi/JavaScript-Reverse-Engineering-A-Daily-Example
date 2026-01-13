# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example
@File    ：lgx_20251113_231滑块.py
@Author  ：lgx
@Date    ：2025/11/13 9:55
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
from urllib.parse import urlparse, parse_qs
from urllib.parse import quote
import jmespath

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
        'Referer': "https://www.1688.com/_____tmd_____/punishTextFetch?x5secdata=xg76bb6d32b10f3b0aja3c7abc75e20d607803f8bee733f738801762998969a1732647551a1750343195abaac2an2212618459073a33b0d26496e1deddc1b0c6cbfd45f803f7e__bx__www.1688.com%3A443&language=cn&action=captcha&v=0017859140331702328",
        'Cookie': ""
    }

    response = requests.get(url, headers=headers, verify=False)

    text = response.text
    start = text.find("window._config_ = ") + len("window._config_ = ")
    end = text.find("};", start) + 1  # 找到结尾的 `];`
    json_str = text[start:end].strip()
    data = demjson3.decode(json_str)
    # 请求punish
    response_punish = requests.get(data["url"], headers=headers, verify=False)
    text_punish = response_punish.text
    start = text_punish.find("window._config_ = ") + len("window._config_ = ")
    end = text_punish.find("};", start) + 1  # 找到结尾的 `];`
    json_str_punish = text_punish[start:end].strip()
    data_punish = demjson3.decode(json_str_punish)
    logger.info(f"响应为：{response_punish.text}")
    logger.info(f"响应头为：{response_punish.headers}")

    # 获取验证码
    url = "https://detail.1688.com/offer/975203499296.html/_____tmd_____/gridConnectGet?token=09ac810938e33386efddc07e8921a840&appKey=X82Y__a42d42571fb5c27c19f7c56559c77b7a&ua=234%5Cu00215creKXWUeeP4Ot%2Byl%2BpuIuMItRRzqIvLlMR3NmmmXdOzrvcg4DE3l4Yu48gnm6I4NliL%2B4%2BDL7Vk0jvcffahYsM%2FAYZhNKpMd0y%2BrGsZn3UH9AJ7hwFeOWcOCd%2Bu5N7DQmdNirLZZ3wH9idThpoZnkp%2FcAjenL5cQCyN7scZn3UH924pl7uZOLs%2Fc24HVnoHOQ6NhstZZ3wd9iJTCvcZQkkwgsXH%2BlodOQ5Nhs5cZHwd9iyoCvr%2B8Lp%2Fcsr9evWHQQVmCr2ZZ3UH3sdHPV45Oauvgs5TZ3oHQQLihxWZZ0Z%2BgHgnhLZZQks%2Fcs47VsJOftDxhx4TZ3UH9BHeaXUZQtMrT2YBjUm6HCVWfQcZM3pr9AJThLoZQkpvcs5za%2BjWw8er%2FfhpSkUH9AJ7hLZZQks%2Fc2aYewlRuAy%2BeQkwaAmCWL4ztjnza%2ByrerWfW7NLkyoE8rB7aAh4W1CMNVvSt45pS3IfX1Xq2eWca65ka1yhewm2XVvvtTyfPJIAdFpLPdAt8fB9aTJUfHGuO0cTKHT4JuLivVnpsUr%2BATnwk7N%2F%2B%2FIwJN58EPJ%2FiTNfmFrBejjE4Jnat0P8ePFx%2FVuSgVYkAKhaUFPB2efxaHubEFQ2wpaDYN5VtPyPJ3W9%2BZkXUda%2BNsl7KzDNUVVez00h%2BOJewy%2B1mBaXBjk17jSOC4dNIj%2FmTXv5weqAXvc03iKBOAob1pEyEPb10fp7uEx0%2FnboN1l68D6qLtZHsCX2MrTPuz7vYtPMvuDfB8BVVDGYSlOOZWYkPowsZcVEVBWO%2FeCQxFfPYAV7%2Bt3WLg9cr9vtj1UV1CPf9ifOjPWOBJ5HXaneLaNNcZiePJNVzRXbnG5tLGnLahuv8sjePYP%2B7%2FmoYUUdFRNIS%2FZTYAORqwwx5ZamuwIFcu7fsH5EBmmngPQNtLaWnLd1C8dti0tqLOrPXUpIqC6C9B7xuXK%2BWGsqEYK%2FlcbplMgUCdIiAWYlCfDkq0L5ton9uYsw4rfNABGQhSnOrjV2fOjEEWwZfxVFv5aOrLvaRfIImVqIoUr5IKcmdy7QoAxHlbhzQeTS9qwzCVmSchsftkFBkxDAqpyuep2acd1vcOG9yyjhZDhzGk73t2p%2Bu3%2FmneL6nLlXu0JPLO5X6c4RHB85QinKbsba5%2FDjQ%2B5SajLDtSnEdOXRHoVlGFEUKUlFElzbDBwQcQn20nS5%2FGZ55pE5a74R6EoS46iPoW6ayrYu1hj%2Fc69%2Bpfmty6pn3K6zwR7RHaQYwn88XXU%2FJpX6i7UwBhAs5RDfLiKNp9%2BNXyvUhAk1%2FxEQG%2FWmO3oIh7T15HGLwINbaGlEQFYYuxYdBNblpJ5WsUEtus62OXGRgl6sJkDCtugrPF3euRlQFEad%2F0d523nUYGZUJl7kEgqbXf4Va3mxhXDtxPH0rt7q37wP0BhnPk%2BMdGqtZlGsEaWZGqrCjBaqMHoQulRTL1mWvc%2BA4sauXcqcFCbkDUrW8VrrsQn9Wp2KDMe4Eq7d2Ze0rS60EIZdaWmuf7mSdsx1WAzZFLX%3D&x5secdata=xg1a3fb2efbb48c868ja09ac810938e33386efddc07e8921a8401768267347a-717315356a1174560112abaac3aahconnect33b82436c22e3a2f51fbafd478654bf3f03__bx__detail.1688.com%3A443%2Foffer%2F975203499296.html&language=cn&captchaConfigInfo=%7B%22gridType%22%3A9%7D&n=1&_rand=YE8MFH4JwWBhANXuhAvM17gjcfeA69iyuNt3AlIgoVkYlXdsQr7h7YIjpwV_1vZ-qnI7HpC0S7YpvL7rrmYkRYEwaxbEkHfc31SmoLhSf786vlxa&v=018781138999633618"

    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
        'accept-language': "zh-CN,zh;q=0.9",
        'cache-control': "no-cache",
        'pragma': "no-cache",
        'priority': "u=1, i",
        'referer': "https://detail.1688.com//offer/975203499296.html/_____tmd_____/punish?x5secdata=xfabQOYHGPsEJ-CvCsnRXud-CriGg2RJt5cPLPOrg8-KS_32yaCRLD4K9r1a-5fCilkXD9n68tySSVd4Bz-ec_gY6VPCZAFlYNw4Vi6I1CzlUMdcChHhfuObzTNN62aTTImd1o0OVrzr8ifq6r5L63dHeRt7lLQVzPMAf0buKqoajVrajLKgd_JSknM0IDuUsetxYgaNXwUx7jrFCrZUtjJfwZDRHNeBg-2NSLfJUiFw01RqJEsiLrCULD2CW1RgXN1zjOVBGolOjyc4Tkx0OIzkMvkokSHG10IolyC3M6-PuGJZQSgg0OObe73HDQnZYCE8ijxUCYf_-P74j6rB53SEJ2COO-Xs82bN1h3dlP6-FlFomoYdEf3i-6IxfAWUUUygJHz0H7bSFXfbI3eGk2HnbbRJlWI34TteXeI_JJfzF346iCyL3uBKHF5jE_et2q-JFyvb__0SmsKxZV9Y3CbxLU0-zMvOKDkXZNqTV55Njf49RXZO6BEY5L-DymbwiW5xaYCOhCFAogx1tGR04TVnei7WIfJUEbIF37CLDISKwJu0L7o3iRR64tQiCR0CRRMny-LvJvx8W_OFVCqrL7w4BnJtaGXwB6wOwLz7ZB14BVWNopa2jt4LwKa4fE3Om7CVRIS4qfUdwGDwK80KIB_TKRLcDA9Y9LBRqeqx6wYoO3eneklKH9ihxAbllQ2dQoZs6lwWWrDQRNvZ7NdDc95LVd_1dQCJ9spBfzxa1T4GyK4jSORmooD326lRy8PcpgQ_i5lQFiudZiieGxGzwjwg__bx__detail.1688.com%2foffer%2f975203499296.html&x5step=1",
        'sec-ch-ua': "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\"",
        'sec-ch-ua-mobile': "?0",
        'sec-ch-ua-platform': "\"Windows\"",
        'sec-fetch-dest': "empty",
        'sec-fetch-mode': "cors",
        'sec-fetch-site': "same-origin",
        'Cookie': "cna=4YvsId9d500CAdIVMETHOA/i; bx-cookie-test=1; tfstk=gCyt5GvHxwbiHFwtxl5ho0tYbBj3B6qaYPrWnq0MGyULzzpcb5409vi-fEGf7A2YJ2aUiSjZiyBIV0njlVgfd9ixXIGbnq2AD2NF7NWNQmwYzW7N7OWaJoMaK5vmSNkYczDAraXlElrZex_lrExxY-Djct0ftfaEtW71raXlK1tIHNQujG-JtwnqRcijfxsKO0uBCmaj5XTI20kjhrGsAkiomKTshmTCvmuIlxMblvsKm2gjNo_xRhgDH5x9QrAAr4vXhJnt16qsRKiUpchtPlw9hKtqXf37f2Q9dIOZOolY3nJxMlNzu0a65Z34pkw_Nz_HsVN-DuVYfO9IIRr_Njw5uIZZIVHQC7KXhkHtSrexTFQKPRrQUvGhFgEQLPqapoxfhD4oRlysHTsrBAgspDyc8dgYOSwi_x81kqyLARNA4_wuekiHr4nD1MIpgIlsYctDuU2EF1vrv4jOHIRqTMoKrMIpgIlsYD3lXNd2gXSF."
    }

    response = requests.get(url, headers=headers)

    logger.info(f"图片信息：{response.text}")
    img_json = response.json()
    return {
        "bxuuid": response_punish.headers["bxuuid"],
        "appKey": data_punish['NCAPPKEY'],
        "umidToken": requests.get('https://ynuf.aliapp.org/w/wu.json', headers=headers, verify=False).headers["etag"],
        "x5secdata": parse_qs(urlparse(data['url']).query).get('x5secdata'),
        "encryptToken": jmespath.search('data.encryptToken', img_json),
        "displayedImages": jmespath.search('data.images[*].imageId', img_json),
        "time": 1193,
        "si": {"top": 174.625, "left": 10, "width": 131, "height": 131},
        "ppt": 2,
        "v": "0687489663574652"
    }


def get_bx_pp(data):
    """
    wasm运行
    :return:
    """
    encrypt_pw = requests.post(url="http://localhost:3000/231", data=data)
    logger.info(f"成功获取bx-pp:{encrypt_pw.text}")
    return encrypt_pw.text


def get_bx_et():
    et_list = [
        "gvSnjF9qGw8QtwF9WGtQ8grOwM4tdHtW1_nJw3dz7CR12wd8Ru2ksL0ra0WyZ_f91BQ8FJTPsppEzbRy4hlwHKuETTSJUgf6YU_pwBdkqT10BSEYD96BVHPYMohNMNqWDDkEwQlZ73ple-d5q96BV3ktarQNdujq6kKe4_-w7KpJ4D8PaCuw1L9rTLoUIRA6Fpoe82JabLpjT3-PaOyMFCJe4e5PQxwb8BsPbGPR-VTy9_JVjpYHgO4j40vEDeO2jCizgGvnGIWes0oygOHfuOXLtm69ATfDH6EZxsXVUitd28gwOGvctUjTeVvOkO_ypGySJCCCQMLNY8HvCa51qHKmUkWMxBYVYFDUdsWGUZLGX-rXxHRFyH6-nWBGx6BCjTHr7HxdSEjH0oGewNBcqLj7Nlfc3TSXvgeS7BsMUgRq7q7DV09aeGuSPeJ6IIeF_80vIDd7ER2iu8TeCpOYIR0SPeJ6IIegIqrW8d9BM",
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
    # 参数
    ua = get_bx_ua()
    selectedImageIds = []
    _rand = 'YE8MZsvOEMtfACha6E2SdxdTqFOLcH_ytuOXkyogv_5TTKrAMvXretNvAsH0YTFsB4osHJ1smVto-jcPHO12bMXBYG0zjU7WdVsvvWaRrFScZU7h'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "accept-language": "zh-CN,zh;q=0.9",
        "bx-pp": get_bx_pp(data=data['pp']),
        "bx_et": 1,
        "cache-control": "no-cache",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://detail.1688.com//offer/975203499296.html/_____tmd_____/punish?x5secdata=xfabQOYHGPsEJ-CvCsnRXud-CriGg2RJt5cPLPOrg8-KS_32yaCRLD4K9r1a-5fCilkXD9n68tySSVd4Bz-ec_gY6VPCZAFlYNw4Vi6I1CzlUMdcChHhfuObzTNN62aTTImd1o0OVrzr8ifq6r5L63dHeRt7lLQVzPMAf0buKqoajVrajLKgd_JSknM0IDuUsetxYgaNXwUx7jrFCrZUtjJfwZDRHNeBg-2NSLfJUiFw01RqJEsiLrCULD2CW1RgXN1zjOVBGolOjyc4Tkx0OIzkMvkokSHG10IolyC3M6-PuGJZQSgg0OObe73HDQnZYCE8ijxUCYf_-P74j6rB53SEJ2COO-Xs82bN1h3dlP6-FlFomoYdEf3i-6IxfAWUUUygJHz0H7bSFXfbI3eGk2HnbbRJlWI34TteXeI_JJfzF346iCyL3uBKHF5jE_et2q-JFyvb__0SmsKxZV9Y3CbxLU0-zMvOKDkXZNqTV55Njf49RXZO6BEY5L-DymbwiW5xaYCOhCFAogx1tGR04TVnei7WIfJUEbIF37CLDISKwJu0L7o3iRR64tQiCR0CRRMny-LvJvx8W_OFVCqrL7w4BnJtaGXwB6wOwLz7ZB14BVWNopa2jt4LwKa4fE3Om7CVRIS4qfUdwGDwK80KIB_TKRLcDA9Y9LBRqeqx6wYoO3eneklKH9ihxAbllQ2dQoZs6lwWWrDQRNvZ7NdDc95LVd_1dQCJ9spBfzxa1T4GyK4jSORmooD326lRy8PcpgQ_i5lQFiudZiieGxGzwjwg__bx__detail.1688.com%2foffer%2f975203499296.html&x5step=1",
        'Cookie': "cna=4YvsId9d500CAdIVMETHOA/i; tfstk=gbVo7vYzU8kWgLSxHSG5UNuOwqBANbGQTkdKvXnF3mob98ndF6bnm2veYBzExkqxc0oRRwOnLmuk4LkETmuqy40ez2ze-2rY00S5N_ZYDPZ09g15NoEx0yrndaiKYDqL88QA61U7PXGUKGCO6wy81t2n8Q-KgEu-t4oSdHTgPXGFXEdFB1472lXiSulFojunS4lELD7m0Vn2a2Rr8n7mcmuyTXur3quZ8p-zYX70umgET4rEUZ4qwWREjWPbgMIDBX9reCVxrYmaz0z8ySrMXc4rmBREq4DkezoDTBP0Lr7le0W6kDG-VzuuA1OSav2UwjPP06laCoVnQfXdPYz3nkG8gwJrb8E-p7MD4LuiZ0DaaxCGurMUnSc8aM9_krmrIjeAhgHKZu2sfYWfck4m2kPo33jxvRUYaxqNDIqIKJP-g7SVsgz63d5BvBgVJSJBdYujocQz0wvT7s7XHZbDCTMrl4IOoZvBdYujocQcodtIUqgRX"
    }
    url = f"https://detail.1688.com/offer/page/detail.htm/_____tmd_____/slide?slidedata={quote(json.dumps(slidedata, separators=(',', ':')))}x5secdata={data['SECDATA']}&ppt=4&_rand=tbYEWRJLJF_PALyoIfPxaqKPIw6S4R2GMGbY_8dwQPkhDqh0KKlE0zT-cLbnySD6MDuhzYvC0XO3WfnPkIMh2O2BR-cgyQ8-gnjWzKoOZZqMeq_n&landscape=1&ts={math.ceil(time.time() * 1000)}&v={str(random.random()).replace('.', '')}"
    response = requests.get(url, headers=headers, verify=False)
    logger.info(response.text)
    cookie_sec5 = dict_from_cookiejar(response.cookies)
    logger.info(f"成功获取sec-cookie为：{cookie_sec5}")
    return cookie_sec5


if __name__ == '__main__':
    data = get_capcha()
    result = decrypt(data)
    logger.info(result)
