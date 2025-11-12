import asyncio
from crawl4ai import AsyncWebCrawler


async def main():
    async with AsyncWebCrawler(verbose=True) as crawler:
        result = await crawler.arun(
            url="https://detail.1688.com/offer/975203499296.html",
            # extract_rules={
            #     "title": "商品标题",
            #     "price": "当前价格",
            #     "stock": "库存数量",
            #     "sku": "商品规格参数",
            #     "description": "商品描述"
            # }
        )

        # 调试：打印整个结果对象
        print(result.markdown)


if __name__ == "__main__":
    asyncio.run(main())