from ssl import SSLCertVerificationError
import requests
sess = requests.session()
from collections import OrderedDict
import sys

# 设置标准输出编码为 UTF-8，避免 Windows 控制台乱码
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

url = "https://match.yuanrenxue.cn/api2/3"

headers = OrderedDict([
    ('Host', 'match.yuanrenxue.cn'),
    ('Connection', 'keep-alive'),
    ('Pragma', 'no-cache'),
    ('Cache-Control', 'no-cache'),
    ('sec-ch-ua-platform', '"Windows"'),
    ('X-Requested-With', 'XMLHttpRequest'),
    ('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36'),
    ('Accept', '*/*'),
    ('sec-ch-ua', '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"'),
    ('sec-ch-ua-mobile', '?0'),
    ('Sec-Fetch-Site', 'same-origin'),
    ('Sec-Fetch-Mode', 'cors'),
    ('Sec-Fetch-Dest', 'empty'),
    ('Referer', 'https://match.yuanrenxue.cn/match/3'),
    ('Accept-Encoding', 'gzip, deflate, br, zstd'),
    ('Accept-Language', 'zh-CN,zh;q=0.9'),
    ('Cookie', 'Hm_lvt_f80b2b389f44bbfb3bfe1704817d44e0=1777262453,1777272766,1777546424,1778031332; HMACCOUNT=B7075EED4CD078AF; sessionid=pc0sgh6733htu3d8o6uaj0k3mv54e5wm; m=af7c134ccd0c964452e899cab4c9b31e|1778052897616; Hm_lpvt_f80b2b389f44bbfb3bfe1704817d44e0=1778055721')
])

response = sess.get(url, headers=headers)

print("=== 响应状态码 ===")
print(response.status_code)
print("\n=== 响应头 ===")
for key, value in response.headers.items():
    print(f"{key}: {value}")

