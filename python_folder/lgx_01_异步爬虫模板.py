# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_01_异步爬虫模板.py
@Author  ：lgx
@Date    ：2025/9/11 11:17 
@Desc    ：后续异步爬虫使用下述模板编写
"""

# -*- coding: utf-8 -*-
import asyncio
import random
from httpx import AsyncClient


class SimpleAsyncSpider:
    def __init__(self, max_concurrent=5):
        self.client = AsyncClient()
        self.semaphore = asyncio.Semaphore(max_concurrent)  # 并发控制

    async def fetch_list(self):
        """获取所有需要抓取详情的ID或URL列表"""
        # 示例：模拟从分页接口获取 job_id 列表
        job_ids = []
        for page in range(1, 4):  # 假设3页
            print(f"Fetching list page {page}")
            await asyncio.sleep(0.2)  # 模拟网络延迟
            # 这里替换为真实请求和解析逻辑
            job_ids.extend([f"job_{page}_{i}" for i in range(1, 6)])  # 每页5个
        return job_ids

    async def fetch_detail(self, job_id):
        """抓取单个详情页"""
        async with self.semaphore:
            print(f"Fetching detail for {job_id}")
            await asyncio.sleep(random.uniform(0.5, 1))  # 模拟请求耗时
            # 这里替换为真实请求和解析逻辑
            return {
                'job_id': job_id,
                'title': f"Title of {job_id}",
                'content': f"Detail content of {job_id}"
            }

    async def run_tasks(self):
        """主流程：先拿列表，再并发抓详情"""
        # 获取列表数据
        job_ids = await self.fetch_list()

        # 并发抓取详情
        tasks = [self.fetch_detail(job_id) for job_id in job_ids]
        results = await asyncio.gather(*tasks)

        return results


if __name__ == "__main__":
    spider = SimpleAsyncSpider(max_concurrent=3)
    results = asyncio.run(spider.run_tasks())
    for r in result:
        print(r)
    print(result)
    print("职位数：", len(result))

