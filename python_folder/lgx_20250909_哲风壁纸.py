# -*- coding: UTF-8 -*-、
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example
@File    ：lgx_20250909_zf.py
@Author  ：lgx
@Date    ：2025/9/10 9:57
@Desc    ：哲风壁纸，未添加IP，一个IP应该只能下载五张
"""
import json
from urllib.parse import urlparse, unquote
from lxml import html
import loguru
import os
import base64
import requests
import aiofiles
from curl_cffi import AsyncSession
import asyncio
import requests
from ua_generator import generate
logging = loguru.logger
import random

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
    'Accept': "application/json",
    'Accept-Language': "zh-CN,zh;q=0.9",
    'Cache-Control': "no-cache",
    'Pragma': "no-cache",
}


class ZFWallpaperSpider:
    def __init__(self, max_concurrent=5, download_folder="C:\\Users\\Administrator\\Desktop\\waller_paper"):
        self.semaphore = asyncio.Semaphore(1)
        self.download_folder = download_folder
        self.client = AsyncSession(headers=headers)
        # 隧道代理配置 - 让代理服务端自动管理IP轮换
        self.proxy_config = {
            "user": 'F3960EFE',
            "password": 'AA5D460FFC75',
            "channel": "111",
            "time": 4,
            "decode":110000,
            "server": 'tun-igkddr.qg.net:27373'
        }



    def get_tunnel_proxy(self):
        """获取隧道代理配置 - 让服务端自动管理IP轮换"""
        # 构建隧道代理URL格式: http://user:password:channel:ttl@server:port
        proxyUrl = "http://%(user)s:%(password)s:C%(channel)s:T%(time)s:A%(decode)s:@%(server)s" % self.proxy_config
        return {
            "http": proxyUrl,
            "https": proxyUrl,
        }

    async def close_resources(self):
        """关闭所有资源"""
        if self.client:
            await self.client.close()

    async def save_image(self, data, url):
        """
        保存二进制图片数据到本地
        :param data: 二进制数据
        :param url: 下载的url
        :return: 保存的文件路径
        """
        # 创建保存目录
        os.makedirs(self.download_folder, exist_ok=True)

        # 解析URL，获取路径部分
        parsed_url = urlparse(url)
        path = parsed_url.path

        if "mp4" in path:
            return path

        # 提取文件名（含参数）
        filename_with_params = path.split("/")[-1]

        # 去除参数，保留纯文件名
        filename = filename_with_params.split("?")[0]

        # 完整路径
        file_path = os.path.join(self.download_folder, filename)

        # 保存文件
        try:
            async with aiofiles.open(file_path, 'wb') as f:
                await f.write(data)
            logging.info(f"✅ 图片/动态壁纸保存成功: {file_path}")
            return file_path
        except Exception as e:
            logging.error(f"❌ 保存失败: {e}")
            return None

    async def challenge(self):
        url = "https://haowallpaper.com/link/pc/certify/challenge"
        response = await self.client.get(url)
        return response.json()

    async def get_payload(self, data=None):
        """
        执行JS代码生成payload
        """
        try:
            # 执行JS函数并传入参数
            js_result = requests.post(url="http://localhost:3000/zf", data=data)
            js_result = json.loads(js_result.text)
            js_result['signature'] = data['signature']
            logging.info(f"JavaScript 返回值: {js_result}")
            return js_result
        except Exception as e:
            logging.error(f"执行 JavaScript 时出错: {e}")
            return None

    async def get_verify(self, payload):
        # 将payload进行base64编码
        json_bytes = payload.encode('utf-8')
        encoded_bytes = base64.b64encode(json_bytes)
        encoded_str = encoded_bytes.decode('utf-8')

        url = f"https://haowallpaper.com/link/pc/certify/verify?payload={encoded_str}"
        cookie_data = self.client.cookies.get('askId')

        if cookie_data is None:
            raise ValueError("没有cookie，失败了，ackid没有")

        ack = unquote(cookie_data)

        # 伪造请求头
        browsers = ['chrome', 'firefox', 'safari', 'edge']
        platforms = ['windows', 'macos', 'linux']

        self.client.headers.update({
            'token': f"{ack}",
            'User-Agent': generate(browser=random.choice(browsers), platform=random.choice(platforms)).text
        })

        response = await self.client.post(url)
        logging.info(response.text)
        return response

    async def fetch_list(self):
        data_list = []
        for page in range(1, 10):
            url = f"https://haowallpaper.com/homeView?isSel=true&page={page}"
            response = await self.client.get(url)
            tree = html.fromstring(response.text)
            cards = tree.xpath('//div[@class="card"]')

            for card in cards:
                href = card.xpath("./div[2]/div/a/@href")[0]
                data_list.append({'url': href})

        return data_list

    async def fetch_detail(self, response_data):
        async with self.semaphore:  # 信号量应该在最开始就生效
            logging.info("start...-----------------------------------------------")
            # 设置隧道代理 - 让服务端自动管理IP轮换
            self.client.proxies = self.get_tunnel_proxy()
            base_url = 'https://haowallpaper.com/link/common/file/getCompleteUrl/'
            url = response_data.get('url').replace('/homeViewLook/', base_url)
            # 伪装请求头
            referer = 'https://haowallpaper.com' + response_data.get('url')
            self.client.headers.update({'Referer': referer})

            # 获取cookie
            await self.client.get(referer)

            # 进行challenge和verify
            challenge_data = await self.challenge()
            logging.info(f"challege返回值为：{challenge_data}")

            payload = await self.get_payload(data=challenge_data)
            if payload is None:
                raise ValueError("payload没有产生，应该是js执行错误")

            payload_str = json.dumps(payload)
            await self.get_verify(payload_str)

            logging.info(f"cookie为：{self.client.cookies}")

            # 发送请求获取最终url
            logging.info(f"正在爬取:{url}")

            # 伪造请求头
            browsers = ['chrome', 'firefox', 'safari', 'edge']
            platforms = ['windows', 'macos', 'linux']

            self.client.headers.update({
                'User-Agent': generate(browser=random.choice(browsers), platform=random.choice(platforms)).text
            })


            response = await self.client.get(url=url,impersonate="chrome120")
            logging.info(f"获取最终页面response:{response.text}")
            if response.json().get("status") != 200:
                logging.error(f"请求失败: 休息10秒")
                await asyncio.sleep(10)
                return "请求失败"
            else:
                finally_url = response.json()['data']
                try:
                    picture = requests.get(url=finally_url)
                except Exception as e:
                    logging.error(f"获取最终url失败: {e}")
                
                success = await self.save_image(picture.content, url=finally_url)

                data = {
                    'url': finally_url,
                    'success': success
                }

                logging.info("end...-----------------------------------------------")
                await asyncio.sleep(2)
                return data

    async def run_tasks(self):
        """主流程"""
        try:
            # 获取列表数据
            job_ids = await self.fetch_list()
            # 并发抓取详情
            tasks = [self.fetch_detail(job_id) for job_id in job_ids]
            data_results = await asyncio.gather(*tasks)
            return data_results
        finally:
            await self.close_resources()



if __name__ == "__main__":
    spider = ZFWallpaperSpider(max_concurrent=1)
    results = asyncio.run(spider.run_tasks())
    for r in results:
        print(r)
    print("成功抓取的壁纸数：", len(results))
