# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example
@File ：lgx_20251112_1688.py
@Author ：liuguoxi
@Date ：2025/11/12 21:11
@Desc : 添加描述
"""
import asyncio
import random
from httpx import AsyncClient
import time
import requests
from requests.utils import dict_from_cookiejar
from urllib.parse import quote ,urlencode
import execjs
from loguru import logger
import json
import demjson3


proxies = {
    "proxyList": [
        "116.208.192.138:19612",
        "36.25.243.10:21208"
    ],
    "password": "uy4550fk",
    "username": "d2571944370"
}

def get_proxy():
    """随机选择一个代理并格式化"""
    proxy = random.choice(proxies["proxyList"])
    username = proxies["username"]
    password = proxies["password"]
    return f"http://{username}:{password}@{proxy}"

def get_requests_proxies():
    """为requests库生成代理配置"""
    proxy_url = get_proxy()
    return {
        'http': proxy_url,
        'https': proxy_url
    }

def get_httpx_proxies():
    from httpx import Proxy
    """为httpx库生成代理配置"""
    proxy_url = get_proxy()
    return proxy_url

def get_cna():
    timestamp = str(int(time.time() * 1000))
    proxy_config = get_requests_proxies()
    response = requests.get(
        f"https://log.mmstat.com/eg.js?t={timestamp}",
        # proxies=proxy_config,
        verify=False,
        timeout=30
    )
    return dict_from_cookiejar(response.cookies)


def get__m_h5_tk():
    url = "https://h5api.m.1688.com/h5/mtop.relationrecommend.wirelessrecommend.recommend/2.0/?jsv=2.7.4&appKey=12574478&api=mtop.relationrecommend.WirelessRecommend.recommend"

    headers = {
        'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        'accept-language': "zh-CN,zh;q=0.9",
        'cache-control': "no-cache",
        'pragma': "no-cache",
        'referer': "https://s.1688.com/",
    }

    proxy_config = get_requests_proxies()
    response = requests.get(
        url,
        headers=headers,
        # proxies=proxy_config,
        verify=False,
        timeout=30
    )

    return dict_from_cookiejar(response.cookies)


def decrypt(_m_h5_tk, current_timestamp, data, appkey="12574478"):
    pre_sign_str = f'{_m_h5_tk.get("_m_h5_tk").split("_")[0]}&{current_timestamp}&{appkey}&' + data
    sign_js_path = '../js_folder/lgx_20251112_1688.js'
    sign = execjs.compile(open(sign_js_path).read()).call('sign', pre_sign_str)
    # sign = md5_string(pre_sign_str)
    return {"sign": sign, "t": current_timestamp}


class SimpleAsyncSpider:
    def __init__(self, max_concurrent=5):
        # 为异步客户端配置代理
        self.proxy_config = get_httpx_proxies()
        self.client = AsyncClient(
            verify=False,
            # proxy=self.proxy_config,
            timeout=30.0
        )
        self.semaphore = asyncio.Semaphore(max_concurrent)  # 并发控制
        self.proxy = []

    def _extract_brand(self, data: dict) -> str:
        """提取品牌"""
        try:
            feature_attributes = data.get('result', {}).get('global', {}).get('globalData', {}).get('model', {}).get(
                'offerDetail', {}).get('featureAttributes', [])
            for attr in feature_attributes:
                if attr.get('name') == '品牌':
                    return attr.get('value', '')
        except Exception as e:
            logger.error(f"解析品牌失败: {e}")
        return ''

    def _extract_title_description(self, data: dict) -> tuple:
        """提取标题和描述"""
        try:
            title = data.get('result', {}).get('data', {}).get('productTitle', {}).get('fields', {}).get('title', '')
            return title, title
        except Exception as e:
            logger.error(f"解析标题失败: {e}")
        return '', ''

    def _extract_price(self, data: dict) -> str:
        """提取价格"""
        try:
            return data.get('result', {}).get('data', {}).get('mainPrice', {}).get('fields', {}).get('finalPriceModel',
                                                                                                     {}).get(
                'onHandPrice', '')
        except Exception as e:
            logger.error(f"解析价格失败: {e}")
        return ''

    def _extract_rating(self, data: dict) -> str:
        """提取评分"""
        try:
            return data.get('result', {}).get('data', {}).get('productTitle', {}).get('fields', {}).get('rateInfo',
                                                                                                        {}).get(
                'goodsGrade', '')
        except Exception as e:
            logger.error(f"解析评分失败: {e}")
        return ''

    def _extract_image(self, data: dict) -> str:
        """提取图片"""
        try:
            image_list = data.get('result', {}).get('global', {}).get('globalData', {}).get('model', {}).get(
                'offerDetail', {}).get('imageList', [])
            if image_list:
                return image_list[0].get('fullPathImageURI', '')
        except Exception as e:
            logger.error(f"解析图片失败: {e}")
        return ''

    def _extract_seller_name(self, data: dict) -> str:
        """提取卖家名称"""
        try:
            return data.get('result', {}).get('data', {}).get('productTitle', {}).get('fields', {}).get('shopInfo',
                                                                                                        {}).get(
                'companyName', '')
        except Exception as e:
            logger.error(f"解析卖家名称失败: {e}")
        return ''

    def _extract_sales_quantity(self, data: dict) -> str:
        """提取销量"""
        try:
            sales = data.get('result', {}).get('data', {}).get('productTitle', {}).get('fields', {}).get('saleNum', '')
            if '+' in sales:
                sales = sales.replace('+', '')
            if '万' in sales:
                sales = str(float(sales.replace('万', '')) * 10000)
            return sales
        except Exception as e:
            logger.error(f"解析销量失败: {e}")
        return ''

    def _extract_launch_time(self, data: dict) -> str:
        """提取上架时间"""
        try:
            feature_attributes = data.get('result', {}).get('global', {}).get('globalData', {}).get('model', {}).get(
                'offerDetail', {}).get('featureAttributes', [])
            for attr in feature_attributes:
                if attr.get('name') == '产品上市时间':
                    return attr.get('value', '')
        except Exception as e:
            logger.error(f"解析上架时间失败: {e}")
        return ''

    def _extract_start_order(self, data: dict) -> str:
        """提取起订数"""
        try:
            return data.get('result', {}).get('data', {}).get('mainPrice', {}).get('fields', {}).get('finalPriceModel',
                                                                                                     {}).get(
                'tradeWithoutPromotion', {}).get('offerBeginAmount', '')
        except Exception as e:
            logger.error(f"解析起订数失败: {e}")
        return ''

    def _extract_price_range(self, data: dict) -> str:
        """提取价格范围"""
        try:
            return data.get('result', {}).get('data', {}).get('mainPrice', {}).get('fields', {}).get('finalPriceModel',
                                                                                                     {}).get(
                'tradeWithoutPromotion', {}).get('offerPriceDisplay', '')
        except Exception as e:
            logger.error(f"解析价格范围失败: {e}")
        return ''

    async def fetch_list(self):
        """获取所有需要抓取详情的ID或URL列表"""
        offerid_data = []
        logger.info(f"开始获取相关加密初始值")
        m_h5_data = get__m_h5_tk()
        keywords = quote("女装")
        page = 3
        sign_data = '{"appId":32517,"params":"{\\"verticalProductFlag\\":\\"pcmarket\\",\\"searchScene\\":\\"pcOfferSearch\\",\\"charset\\":\\"utf8\\",\\"beginPage\\":\\"' + str(
            page) + '\\",\\"pageSize\\":60,\\"keywords\\":\\"' + keywords + '\\",\\"spm\\":\\"a260k.home2025.category.dL2.66333597f9J84z\\",\\"method\\":\\"getOfferList\\"}"}'
        t = int(time.time() * 1000)
        logger.info(f"初始值分别是：t={t},m={m_h5_data},s={sign_data}")
        decrypt_result = decrypt(_m_h5_tk=m_h5_data, data=sign_data, current_timestamp=t)
        logger.info(f"加密结果为：{decrypt_result}")

        cookies = m_h5_data

        headers = {
            'accept': '*/*',
            'accept-language': 'zh-CN,zh;q=0.9',
            'cache-control': 'no-cache',
            'pragma': 'no-cache',
            'referer': 'https://s.1688.com/',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36',
        }

        params = {
            'jsv': '2.7.4',
            'appKey': '12574478',
            't': decrypt_result["t"],
            'sign': decrypt_result["sign"],
            'api': 'mtop.relationrecommend.WirelessRecommend.recommend',
            'ignoreLogin': 'true',
            'prefix': 'h5api',
            'v': '2.0',
            'dataType': 'jsonp',
            'jsonpIncPrefix': 'fetchTpp_32517_getOfferList',
            'timeout': '20000',
            'type': 'jsonp',
            'callback': 'mtopjsonpfetchTpp_32517_getOfferList7',
            'data': sign_data,
        }

        response = await self.client.get(
            'https://h5api.m.1688.com/h5/mtop.relationrecommend.wirelessrecommend.recommend/2.0/',
            params=params,
            cookies=cookies,
            headers=headers,
        )

        text = response.text
        start = text.find("mtopjsonpfetchTpp_32517_getOfferList7") + len("mtopjsonpfetchTpp_32517_getOfferList7") + 1
        end = text.find("})", start) + 1  # 找到结尾的 `];`
        json_str = text[start:end].strip()
        for i in json.loads(json_str).get('data', {}).get('data', {}).get('OFFER', {}).get('items', []):
            offerid_data.append({"offerid": i.get('data', {}).get('offerId')})
        return offerid_data

    async def fetch_detail(self, job_id):
        """抓取单个详情页"""
        async with self.semaphore:
            print(f"Fetching detail for {job_id['offerid']}")
            await asyncio.sleep(random.uniform(1, 3))  # 模拟请求耗时

            url = f"https://detail.1688.com/offer/{job_id['offerid']}.html"

            headers = {
                'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
                'Accept': "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
                'accept-language': "zh-CN,zh;q=0.9",
                'cache-control': "no-cache",
                'pragma': "no-cache",
                'priority': "u=0, i",
                'sec-ch-ua': "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
                'sec-ch-ua-mobile': "?0",
                'sec-ch-ua-platform': "\"Windows\"",
                'sec-fetch-dest': "document",
                'sec-fetch-mode': "navigate",
                'sec-fetch-site': "none",
                'sec-fetch-user': "?1",
                'upgrade-insecure-requests': "1",
                'Cookie': urlencode(get_cna())
            }

            response = await self.client.get(url, headers=headers)
            text = response.text
            start = text.find("window.contextPath,") + len("window.contextPath, ") - 1
            end = text.find("});", start) + 1
            json_str = text[start:end].strip()
            data = ''
            try:
                data = demjson3.decode(json_str)
            except Exception as e:
                logger.error(f"解析数据失败: {e}")
                self.proxy.append(self.proxy_config)
                self.proxy_config= get_httpx_proxies()
                while True:
                    if self.proxy_config in self.proxy:
                        # self.proxy_config = get_httpx_proxies()
                        pass
                    else:
                        break
                self.client = AsyncClient(
                    verify=False,
                    proxy=self.proxy_config,
                    timeout=30.0
                )
                logger.info(f"重试获取数据,代理为: {self.proxy_config}")

            brand = self._extract_brand(data)
            title, description = self._extract_title_description(data)
            price = self._extract_price(data)
            currency = 'CNY'
            rating = self._extract_rating(data)
            imageUrl = self._extract_image(data)
            sellerName = self._extract_seller_name(data)
            salesQuantity = self._extract_sales_quantity(data)
            launchTime = self._extract_launch_time(data)
            startOrder = self._extract_start_order(data)
            priceRange = self._extract_price_range(data)
            return {
                'brand': brand,
                'title': title,
                'description': description,
                'price': price,
                'currency': currency,
                'rating': rating,
                'imageUrl': imageUrl,
                'sellerName': sellerName,
                'salesQuantity': salesQuantity,
                'launchTime': launchTime,
                'startOrder': startOrder,
                'priceRange': priceRange,
            }

    async def run_tasks(self):
        """主流程：先拿列表，再并发抓详情"""
        # 获取列表数据
        job_ids = await self.fetch_list()

        # 并发抓取详情
        tasks = [self.fetch_detail(job_id) for job_id in job_ids]
        results = await asyncio.gather(*tasks)

        return results

    async def close(self):
        """关闭客户端"""
        await self.client.aclose()


if __name__ == "__main__":
    spider = SimpleAsyncSpider(max_concurrent=10)
    try:
        results = asyncio.run(spider.run_tasks())
        for r in results:
            print(r)
        print(results)
        print("职位数：", len(results))
    finally:
        asyncio.run(spider.close())