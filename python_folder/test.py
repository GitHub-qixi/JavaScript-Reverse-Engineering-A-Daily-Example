import requests
import json
url = "https://match.yuanrenxue.cn/api/question/2"

params = {
  'page': "1",
  'pageSize': "10",
  'kw': ""
}

headers = {
  'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
  'Accept': "application/json, text/javascript, */*; q=0.01",
  'accept-language': "zh-CN,zh;q=0.9",
  'cache-control': "no-cache",
  'pragma': "no-cache",
  'priority': "u=1, i",
  'referer': "https://match.yuanrenxue.cn/match/2",
  'sec-ch-ua': "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
  'sec-ch-ua-mobile': "?0",
  'sec-ch-ua-platform': "\"Windows\"",
  'sec-fetch-dest': "empty",
  'sec-fetch-mode': "cors",
  'sec-fetch-site': "same-origin",
  'x-requested-with': "XMLHttpRequest",
  'Cookie': "Hm_lvt_f80b2b389f44bbfb3bfe1704817d44e0=1777258106,1777260816,1777262453,1777272766; HMACCOUNT=356F63CF5E776250; Hm_lpvt_f80b2b389f44bbfb3bfe1704817d44e0=1777272943; m=06e9660ef27d441a1d17161acaaf51fa|1777272946729"
}

response = requests.get(url, params=params, headers=headers)
text = json.loads(response.text)
with open("js_code.js","w") as f:
  f.write(text.get("data"))
print("完毕")