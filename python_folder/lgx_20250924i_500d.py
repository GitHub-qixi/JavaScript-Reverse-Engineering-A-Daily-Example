import requests
session = requests.Session()

# 获取rsa的publickey
url = "https://www.500d.me/common/public_key/?_=1758707403667"

headers = {
  'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
  'Accept': "application/json, text/javascript, */*; q=0.01",
  'Accept-Language': "zh-CN,zh;q=0.9",
  'Cache-Control': "no-cache",
  'Pragma': "no-cache",
  'Referer': "https://www.500d.me/",
  'X-Requested-With': "XMLHttpRequest"
}

response = session.get(url, headers=headers)
data = response.json()
print(f"获取的公钥为：{data}")

encrypt_pw = requests.post(url="http://localhost:3000/500d", data=data)
print(f"对于公钥的密文为{encrypt_pw.text}")


login_url = "https://www.500d.me/login/submit/"

payload = {
  'username': "13036719985",
  'enPassword': encrypt_pw.json()["pw"],
  'service': "",
  'remember': "true"
}

headers['token'] = session.cookies.get('token')

response = session.post(login_url, data=payload, headers=headers)

print(response.text)

