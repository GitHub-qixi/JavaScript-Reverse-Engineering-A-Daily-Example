from ssl import SSLCertVerificationError
import requests
from collections import OrderedDict
import sys
import json
import time

sum = 0
for i in range(5):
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

    sess = requests.session()
    sess.headers = {}
    sess.headers = headers

    print(sess.get(url).headers)
    if i+1 == 5:
        headers2 = OrderedDict([
        ('Host', 'match.yuanrenxue.cn'),
        ('Connection', 'keep-alive'),
        ('Pragma', 'no-cache'),
        ('Cache-Control', 'no-cache'),
        ('sec-ch-ua-platform', '"Windows"'),
        ('X-Requested-With', 'XMLHttpRequest'),
        ('User-Agent', 'yuanrenxue'),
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
        sess.headers = {}
        sess.headers = headers2
    question_url = f"https://match.yuanrenxue.cn/api/question/3?page={i+1}&pageSize=10&kw="
    response = sess.get(question_url)
    data = json.loads(response.text)
    print(data)
    for i in data.get("data"):
        sum+=i
print(sum)


