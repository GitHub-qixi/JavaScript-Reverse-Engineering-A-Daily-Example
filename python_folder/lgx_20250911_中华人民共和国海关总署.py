# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20250911_中华人民共和国海关总署.py
@Author  ：lgx
@Date    ：2025/9/11 10:45 
@Desc    ：此网址验证码在前端校验，后端没有检验。直接首次访问拿到cookie，然后复制使用到数据接口即可以拿到数据。
          这个验证方式可以看看，主要使用的是将8张图片，随机产生需要滑动距离，依据距离扣出滑块位置。
          js_floder下有这个相关js代码，只是用来看看，并无用处
          12/15新增反调试，无法绕过
"""

import requests

session = requests.session()

def get_cookie():
    url = "http://stats.customs.gov.cn/queryData/toCaptchaView?pageNum=1&codeLength=8&currentStartTime=202401&currentEndTime=202507&currentRecentTime=202506&currentDateBySource=202507&selectTableState=1&orderType=CODE%20ASC%20DEFAULT&iEType=1&currencyType=rmb&year=2025&startMonth=7&endMonth=7&outerField1=CODE_TS&outerValue1=&outerField2=&outerValue2=&outerField3=&outerValue3=&outerField4=&outerValue4="

    headers = {
      'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
      'Accept': "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
      'Accept-Language': "zh-CN,zh;q=0.9,en;q=0.8",
      'Cache-Control': "no-cache",
      'Pragma': "no-cache",
      'Referer': "http://stats.customs.gov.cn/queryData/queryDataByWhere;jsessionid=rQU2e3OVpVAuU9mFSQfa8FLH8FVGzzJNGxBXCi73H_e_1X6GB42N\\u0021-33626700",
      'Upgrade-Insecure-Requests': "1"
    }

    session.headers.update(headers)

    session.get(url)


def get_data():

    get_cookie()

    url = "http://stats.customs.gov.cn/queryData/getQueryDataListByWhere"

    payload = {
      'pageSize': "10",
      'pageNum': "1",
      'iEType': "1",
      'currencyType': "rmb",
      'year': "2025",
      'startMonth': "7",
      'endMonth': "7",
      'monthFlag': "",
      'unitFlag': "true",
      'unitFlag1': "true",
      'codeLength': "8",
      'outerField1': "CODE_TS",
      'outerField2': "",
      'outerField3': "",
      'outerField4': "",
      'outerValue1': "",
      'outerValue2': "",
      'outerValue3': "",
      'outerValue4': "",
      'orderType': "CODE ASC DEFAULT",
      'selectTableState': "1",
      'currentStartTime': "202401"
    }

    print("cookie》》",session.cookies.get_dict())
    response = session.post(url, data=payload)
    return response.text

if __name__ == '__main__':
    print(get_data())


# # -*- coding: UTF-8 -*-
# """
# @Project ：JavaScript-Reverse-Engineering-A-Daily-Example
# @File    ：lgx_20250911_中华人民共和国海关总署_async.py
# @Author  ：lgx
# @Date    ：2025/9/11 10:45
# @Desc    ：异步版本实现海关总署数据抓取
# """
#
# import asyncio
# import aiohttp
#
#
# # 异步操作模板核心组件
# class AsyncCrawler:
#     def __init__(self, max_concurrency=5):
#         self.max_concurrency = max_concurrency
#         self.semaphore = asyncio.Semaphore(max_concurrency)
#         self.headers = {
#             'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
#             'Accept': "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
#             'Accept-Language': "zh-CN,zh;q=0.9,en;q=0.8",
#             'Cache-Control': "no-cache",
#             'Pragma': "no-cache",
#             'Upgrade-Insecure-Requests': "1"
#         }
#
#     async def get_cookie(self, session):
#         url = "http://stats.customs.gov.cn/queryData/toCaptchaView?pageNum=1&codeLength=8&currentStartTime=202401&currentEndTime=202507&currentRecentTime=202506&currentDateBySource=202507&selectTableState=1&orderType=CODE%20ASC%20DEFAULT&iEType=1&currencyType=rmb&year=2025&startMonth=7&endMonth=7&outerField1=CODE_TS&outerValue1=&outerField2=&outerValue2=&outerField3=&outerValue3=&outerField4=&outerValue4="
#
#         async with self.semaphore:
#             async with session.get(url, headers=self.headers) as response:
#                 # 获取cookie后自动保存在session中
#                 return True
#
#     async def get_data(self, session):
#         url = "http://stats.customs.gov.cn/queryData/getQueryDataListByWhere"
#
#         payload = {
#             'pageSize': "10",
#             'pageNum': "1",
#             'iEType': "1",
#             'currencyType': "rmb",
#             'year': "2025",
#             'startMonth': "7",
#             'endMonth': "7",
#             'monthFlag': "",
#             'unitFlag': "true",
#             'unitFlag1': "true",
#             'codeLength': "8",
#             'outerField1': "CODE_TS",
#             'orderType': "CODE ASC DEFAULT",
#             'selectTableState': "1",
#             'currentStartTime': "202401"
#         }
#
#         async with self.semaphore:
#             async with session.post(url, data=payload, headers=self.headers) as response:
#                 text = await response.text()
#                 print("Response cookies:", session.cookie_jar._cookies)
#                 return text
#
#     async def run(self):
#         async with aiohttp.ClientSession() as session:
#             # 首先获取cookie
#             await self.get_cookie(session)
#
#             # 获取数据
#             result = await self.get_data(session)
#             print("Data result:", result)
#
#
# if __name__ == '__main__':
#     crawler = AsyncCrawler(max_concurrency=3)  # 设置最大并发数
#     asyncio.run(crawler.run())

