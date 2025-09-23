# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_20250923_test_node_server.py
@Author  ：lgx
@Date    ：2025/9/23 15:30 
@Desc    ：
"""

import requests
from urllib.parse import urlencode

lat_lng = {
    "lng": 120.5811424828,
    "lat": 31.3010678543,
    "Se": "inner",
    "num": 12
}
url = f"http://127.0.0.1:8082/get_LJ_latlng?{urlencode(lat_lng)}"
print(url)
resp = requests.get(url, timeout=10)
print(resp.json())


