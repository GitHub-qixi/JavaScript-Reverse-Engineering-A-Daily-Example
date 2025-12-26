const axios = require('axios');
// 这是请求获取aes的key和iv，但是是固定的，因此可以直接使用，后续需要，则用这个请求得到html，其中有key和iv
// let config = {
//   method: 'GET',
//   url: 'https://app.diandian.com/login',
//   headers: {
//     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
//     'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
//     'accept-language': 'zh-CN,zh;q=0.9',
//     'cache-control': 'no-cache',
//     'pragma': 'no-cache',
//     'priority': 'u=0, i',
//     'referer': 'https://www.diandian.com/',
//     'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
//     'sec-ch-ua-mobile': '?0',
//     'sec-ch-ua-platform': '"Windows"',
//     'sec-fetch-dest': 'document',
//     'sec-fetch-mode': 'navigate',
//     'sec-fetch-site': 'same-origin',
//     'sec-fetch-user': '?1',
//     'upgrade-insecure-requests': '1',
//     'Cookie': 'deviceid=a5d827f36e07076ea09a2bbafb50088; Hm_lvt_4b46d92b8c2be1622e347873de8ada00=1766717368; Hm_lpvt_4b46d92b8c2be1622e347873de8ada00=1766717368; HMACCOUNT=1752B83136ED75C0; Hm_lvt_c420cc498e4250baa6114afe2947045e=1766717368; Hm_lpvt_c420cc498e4250baa6114afe2947045e=1766717368; Hm_lvt_e1382854e68f4d69f837bb54a6d1e22f=1766717368; Hm_lpvt_e1382854e68f4d69f837bb54a6d1e22f=1766717368; _ga=GA1.1.1253369528.1766717370; i18n_redirected=zh; Hm_lvt_8a5bd6e095cd118016489cab0443c2d7=1766717377; Hm_lpvt_8a5bd6e095cd118016489cab0443c2d7=1766717377; Hm_lvt_d185b2974609101d8f9340b5f861ca70=1766717377; Hm_lpvt_d185b2974609101d8f9340b5f861ca70=1766717377; Hm_lvt_beac6fc75c36ba113cbffa9a59b1b18d=1766717377; Hm_lpvt_beac6fc75c36ba113cbffa9a59b1b18d=1766717377; Qs_lvt_404253=1766717376; Qs_pv_404253=996192611299074000; _uetsid=7ffc9c60e20511f0a680f58c76dc21ee|1txpox1|2|g26|0|2186; mediav=%7B%22eid%22%3A%221089729%22%2C%22ep%22%3A%22%22%2C%22vid%22%3A%22%22%2C%22ctn%22%3A%22%22%2C%22vvid%22%3A%22%22%2C%22_mvnf%22%3A1%2C%22_mvctn%22%3A0%2C%22_mvck%22%3A1%2C%22_refnf%22%3A0%7D; _uetvid=7ffcb440e20511f0b05253017d34cc51|81gu5h|1766717380069|2|1|bat.bing.com/p/conversions/c/i; _ga_GVCWL6PNZ2=GS2.1.s1766717369$o1$g1$t1766717395$j34$l0$h0'
//   }
// };
//
// axios.request(config)
//   .then(response => console.log(response.data))
//   .catch(error => console.log('error', error));



const crypto = require('crypto');

/**
 * AES-128-CBC 解密函数
 * @param {string} encryptedHex - 十六进制格式的密文
 * @param {string} keyStr        - 密钥（UTF-8 字符串，必须 16 字节）
 * @param {string} ivStr         - 初始向量（UTF-8 字符串，必须 16 字节）
 * @returns {string} 解密后的明文（UTF-8 字符串）
 */
function decryptAes128Cbc(encryptedHex, keyStr, ivStr) {
  const key = Buffer.from(keyStr, 'utf8');
  const iv = Buffer.from(ivStr, 'utf8');

  // 验证 key 和 iv 长度（AES-128 要求 16 字节）
  if (key.length !== 16) {
    throw new Error('Key must be 16 bytes for AES-128');
  }
  if (iv.length !== 16) {
    throw new Error('IV must be 16 bytes');
  }

  const decipher = crypto.createDecipheriv('aes-128-cbc', key, iv);
  decipher.setAutoPadding(true); // 默认启用 PKCS#7 填充（与大多数加密端一致）

  let decrypted = decipher.update(encryptedHex, 'hex', 'utf8');
  decrypted += decipher.final('utf8');

  return decrypted;
}

// 示例用法
try {
  const ciphertext = 'da18ea1e1dc3ff326e0a1adf8d6e8b06'; // 替换为你的 hex 密文
  const key = 'e2044aa1afa83934';     // 16 字节密钥
  const iv  = 'a0fbd2cabe911ce7';     // 16 字节 IV

  const plaintext = decryptAes128Cbc(ciphertext, key, iv);
  console.log('Decrypted:', plaintext);
} catch (err) {
  console.error('Decryption failed:', err.message);
}



function v(e, path, n, r) {
                var s = n.s
                  , d = n.k
                  , m = n.l
                  , f = n.d
                  , v = n.sort
                  , l = n.num
                  ,a2 = function(t, e) {
                    return t["email"] + t["password"]
                }(e, r)


				let a1 = function(s, t, path, e) {
                    return [s, t, e, path].join("(&&)")
                }(a2, parseInt((new Date).getTime() / 1e3) - 655876800 - f, path, v)




				k = function(content, t, e) {
                    for (var a = Array.from(content), n = Array.from(t), r = a.length, o = n.length, d = String.fromCodePoint, i = 0; i < r; i++)
                        a[i] = d(a[i].codePointAt(0) ^ n[(i + e) % o].codePointAt(0));
                    return a.join("")
                }(a1,decryptAes128Cbc(s,d,m), l)


                return  Buffer.from(k, 'utf8').toString('base64');
            }

let a = v({email: '3535680189@qq.com', password: '54yigeren'},"/v1/user/company/login",{"s": "da18ea1e1dc3ff326e0a1adf8d6e8b06","k": "e2044aa1afa83934","l": "a0fbd2cabe911ce7","d": 3,"sort": "dc","num": 10},"post")
console.log(a)


let data = JSON.stringify({
  "email": "3535680189@qq.com",
  "password": "54yigeren",
  "k": a,
});

let config = {
  method: 'POST',
  url: 'https://api.diandian.com/pc/common/v1/user/company/login',
  headers: {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'Accept': 'application/json, text/plain, */*',
    'Content-Type': 'application/json',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'Cache-Control': 'no-cache',
    'Origin': 'https://app.diandian.com',
    'Pragma': 'no-cache',
    'Referer': 'https://app.diandian.com/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-site',
    'language': 'zh',
    'platform': '3',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
  },
  data: data
};

axios.request(config)
  .then(response => console.log(response.data))
  .catch(error => console.log('error', error));