# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example
@File ：lgx_20260113_处理xpath无法解析到的html.py
@Author ：liuguoxi
@Date ：2026/1/13 22:57
@Desc : 添加描述
"""

from lxml import html
import os

# 读取 HTML 文件
with open("html.html", 'r', encoding='utf-8') as f:
    content = f.read()

# 解析为 lxml 的 ElementTree 对象
tree = html.fromstring(content)

# 使用 XPath 提取内容
results = tree.xpath("//div[@id='cm_cr_dp_d_rating_histogram']//ul/li/span/a/div[last()]/text() | //div[@id='cm_cr_dp_d_rating_histogram']//ul/li/span/span/div[last()]/text()")
print(results)


