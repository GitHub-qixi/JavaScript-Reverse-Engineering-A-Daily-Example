import requests

url = "https://jwgl.xaut.edu.cn/Logon.do"

params = {
  'method': "logon",
  'flag': "sess"
}

headers = {
  'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
  'Accept': "text/plain, */*; q=0.01",
  'Accept-Language': "zh-CN,zh;q=0.9,en;q=0.8",
  'Cache-Control': "no-cache",
  'Content-Length': "0",
  'Origin': "https://jwgl.xaut.edu.cn",
  'Pragma': "no-cache",
  'Referer': "https://jwgl.xaut.edu.cn/Logon.do?method=logon",
  'Sec-Fetch-Dest': "empty",
  'Sec-Fetch-Mode': "cors",
  'Sec-Fetch-Site': "same-origin",
  'X-Requested-With': "XMLHttpRequest",
  'sec-ch-ua': "\"Google Chrome\";v=\"147\", \"Not.A/Brand\";v=\"8\", \"Chromium\";v=\"147\"",
  'sec-ch-ua-mobile': "?0",
  'sec-ch-ua-platform': "\"Windows\"",
  'Cookie': "bzb_njw=81AFFCAC15B66BC16AED56618A84251D; X-LB=2.24.eb72d892.1f90"
}

response = requests.post(url, params=params, headers=headers)

print(response.text)