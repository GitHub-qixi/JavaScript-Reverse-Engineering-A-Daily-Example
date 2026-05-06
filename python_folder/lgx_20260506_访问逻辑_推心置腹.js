document = {};
(function f29(p1215) {
  function f30(p1220, p1221) {
    var v35 = (p1220 & 65535) + (p1221 & 65535);
    return (p1220 >> 16) + (p1221 >> 16) + (v35 >> 16) << 16 | v35 & 65535;
  }
  function f31(p1222, p1223) {
    return p1222 << p1223 | p1222 >>> 32 - p1223;
  }
  function f32(p1224, p1225, p1226, p1227, p1228, p1229) {
    return f30(f31(f30(f30(p1225, p1224), f30(p1227, p1229)), p1228), p1226);
  }
  function f33(p1230, p1231, p1232, p1233, p1234, p1235, p1236) {
    return f32(p1231 & p1232 | ~p1231 & p1233, p1230, p1231, p1234, p1235, p1236);
  }
  function f34(p1237, p1238, p1239, p1240, p1241, p1242, p1243) {
    return f32(p1238 & p1240 | p1239 & ~p1240, p1237, p1238, p1241, p1242, p1243);
  }
  function f35(p1244, p1245) {
    let vA5 = [99, 111, 110, 115, 111, 108, 101];
    let vLS9 = "";
    for (let vLN013 = 0; vLN013 < vA5.length; vLN013++) {
      vLS9 += String.fromCharCode(vA5[vLN013]);
    }
    return vLS9;
  }
  function f36(p1246, p1247, p1248, p1249, p1250, p1251, p1252) {
    return f32(p1247 ^ p1248 ^ p1249, p1246, p1247, p1250, p1251, p1252);
  }
  function f37(p1253, p1254, p1255, p1256, p1257, p1258, p1259) {
    return f32(p1255 ^ (p1254 | ~p1256), p1253, p1254, p1257, p1258, p1259);
  }
  function f38(p1260, p1261) {
    if (p1261) {
      return f37(p1260);
    }
    return f35(p1260);
  }
  function f39(p1262, p1263) {
    let vLS10 = "";
    for (let vLN014 = 0; vLN014 < p1262.length; vLN014++) {
      vLS10 += String.fromCharCode(p1262[vLN014]);
    }
    // return vLS10;
    return "";
  }
  function f40(p1264, p1265) {
    f38();
    qz = [10, 99, 111, 110, 115, 111, 108, 101, 32, 61, 32, 110, 101, 119, 32, 79, 98, 106, 101, 99, 116, 40, 41, 10, 99, 111, 110, 115, 111, 108, 101, 46, 108, 111, 103, 32, 61, 32, 102, 117, 110, 99, 116, 105, 111, 110, 32, 40, 115, 41, 32, 123, 10, 32, 32, 32, 32, 119, 104, 105, 108, 101, 32, 40, 49, 41, 123, 10, 32, 32, 32, 32, 32, 32, 32, 32, 102, 111, 114, 40, 105, 61, 48, 59, 105, 60, 49, 49, 48, 48, 48, 48, 48, 59, 105, 43, 43, 41, 123, 10, 32, 32, 32, 32, 32, 32, 32, 32, 104, 105, 115, 116, 111, 114, 121, 46, 112, 117, 115, 104, 83, 116, 97, 116, 101, 40, 48, 44, 48, 44, 105, 41, 10, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 125, 10, 32, 32, 32, 32, 125, 10, 10, 125, 10, 99, 111, 110, 115, 111, 108, 101, 46, 116, 111, 83, 116, 114, 105, 110, 103, 32, 61, 32, 39, 91, 111, 98, 106, 101, 99, 116, 32, 79, 98, 106, 101, 99, 116, 93, 39, 10, 99, 111, 110, 115, 111, 108, 101, 46, 108, 111, 103, 46, 116, 111, 83, 116, 114, 105, 110, 103, 32, 61, 32, 39, 402, 32, 116, 111, 83, 116, 114, 105, 110, 103, 40, 41, 32, 123, 32, 91, 110, 97, 116, 105, 118, 101, 32, 99, 111, 100, 101, 93, 32, 125, 39, 10];
    eval(f39(qz));
    try {
    //   if (global) {
      if (abc) {
        console.log("人生苦短，何必python？");
      } else {
        while (1) {
          console.log("人生苦短，何必python？");
          // TOLOOK
          debugger;
        }
      }
    } catch (e4) {
    //   return navigator.vendorSub;
      return "";
    }
  }
  // TOLOOK
//    setInterval(f40(), 500); // 确保f13返回一个函数引用而不是一个值
  function f42(p1266, p1267) {
    p1266[p1267 >> 5] |= 128 << p1267 % 32;
    p1266[14 + (p1267 + 64 >>> 9 << 4)] = p1267;
    if (qz) {
      var v91;
      var v92;
      var v93;
      var v94;
      var v95;
      var vLN015 = 1732584193;
      var v96 = -271733879;
      var v97 = -1732584194;
      var vLN016 = 271733878;
    } else {
      var v91;
      var v92;
      var v93;
      var v94;
      var v95;
      var vLN015 = 0;
      var v96 = -0;
      var v97 = -0;
      var vLN016 = 0;
    }
    for (v91 = 0; v91 < p1266.length; v91 += 16) {
      v92 = vLN015;
      v93 = v96;
      v94 = v97;
      v95 = vLN016;
      vLN015 = f33(vLN015, v96, v97, vLN016, p1266[v91], 7, -680876936);
      vLN016 = f33(vLN016, vLN015, v96, v97, p1266[v91 + 1], 12, -389564586);
      v97 = f33(v97, vLN016, vLN015, v96, p1266[v91 + 2], 17, 606105819);
      v96 = f33(v96, v97, vLN016, vLN015, p1266[v91 + 3], 22, -1044525330);
      vLN015 = f33(vLN015, v96, v97, vLN016, p1266[v91 + 4], 7, -176418897);
      vLN016 = f33(vLN016, vLN015, v96, v97, p1266[v91 + 5], 12, 1200080426);
      v97 = f33(v97, vLN016, vLN015, v96, p1266[v91 + 6], 17, -1473231341);
      v96 = f33(v96, v97, vLN016, vLN015, p1266[v91 + 7], 22, -45705983);
      vLN015 = f33(vLN015, v96, v97, vLN016, p1266[v91 + 8], 7, 1770010416);
      vLN016 = f33(vLN016, vLN015, v96, v97, p1266[v91 + 9], 12, -1958414417);
      v97 = f33(v97, vLN016, vLN015, v96, p1266[v91 + 10], 17, -42063);
      v96 = f33(v96, v97, vLN016, vLN015, p1266[v91 + 11], 22, -1990404162);
      vLN015 = f33(vLN015, v96, v97, vLN016, p1266[v91 + 12], 7, 1804603682);
      vLN016 = f33(vLN016, vLN015, v96, v97, p1266[v91 + 13], 12, -40341101);
      v97 = f33(v97, vLN016, vLN015, v96, p1266[v91 + 14], 17, -1502882290);
      v96 = f33(v96, v97, vLN016, vLN015, p1266[v91 + 15], 22, 1236535329);
      vLN015 = f34(vLN015, v96, v97, vLN016, p1266[v91 + 1], 5, -165796510);
      vLN016 = f34(vLN016, vLN015, v96, v97, p1266[v91 + 6], 9, -1069501632);
      v97 = f34(v97, vLN016, vLN015, v96, p1266[v91 + 11], 14, 643717713);
      v96 = f34(v96, v97, vLN016, vLN015, p1266[v91], 20, -373897302);
      vLN015 = f34(vLN015, v96, v97, vLN016, p1266[v91 + 5], 5, -701558691);
      vLN016 = f34(vLN016, vLN015, v96, v97, p1266[v91 + 10], 9, 38016083);
      v97 = f34(v97, vLN016, vLN015, v96, p1266[v91 + 15], 14, -660478335);
      v96 = f34(v96, v97, vLN016, vLN015, p1266[v91 + 4], 20, -405537848);
      vLN015 = f34(vLN015, v96, v97, vLN016, p1266[v91 + 9], 5, 568446438);
      vLN016 = f34(vLN016, vLN015, v96, v97, p1266[v91 + 14], 9, -1019803690);
      v97 = f34(v97, vLN016, vLN015, v96, p1266[v91 + 3], 14, -187363961);
      v96 = f34(v96, v97, vLN016, vLN015, p1266[v91 + 8], 20, 1163531501);
      vLN015 = f34(vLN015, v96, v97, vLN016, p1266[v91 + 13], 5, -1444681467);
      vLN016 = f34(vLN016, vLN015, v96, v97, p1266[v91 + 2], 9, -51403784);
      v97 = f34(v97, vLN016, vLN015, v96, p1266[v91 + 7], 14, 1735328473);
      v96 = f34(v96, v97, vLN016, vLN015, p1266[v91 + 12], 20, -1926607734);
      vLN015 = f36(vLN015, v96, v97, vLN016, p1266[v91 + 5], 4, -378558);
      vLN016 = f36(vLN016, vLN015, v96, v97, p1266[v91 + 8], 11, -2022574463);
      v97 = f36(v97, vLN016, vLN015, v96, p1266[v91 + 11], 16, 1839030562);
      v96 = f36(v96, v97, vLN016, vLN015, p1266[v91 + 14], 23, -35309556);
      vLN015 = f36(vLN015, v96, v97, vLN016, p1266[v91 + 1], 4, -1530992060);
      vLN016 = f36(vLN016, vLN015, v96, v97, p1266[v91 + 4], 11, 1272893353);
      v97 = f36(v97, vLN016, vLN015, v96, p1266[v91 + 7], 16, -155497632);
      v96 = f36(v96, v97, vLN016, vLN015, p1266[v91 + 10], 23, -1094730640);
      vLN015 = f36(vLN015, v96, v97, vLN016, p1266[v91 + 13], 4, 681279174);
      vLN016 = f36(vLN016, vLN015, v96, v97, p1266[v91], 11, -358537222);
      v97 = f36(v97, vLN016, vLN015, v96, p1266[v91 + 3], 16, -722521979);
      v96 = f36(v96, v97, vLN016, vLN015, p1266[v91 + 6], 23, 76029189);
      vLN015 = f36(vLN015, v96, v97, vLN016, p1266[v91 + 9], 4, -640364487);
      vLN016 = f36(vLN016, vLN015, v96, v97, p1266[v91 + 12], 11, -421815835);
      v97 = f36(v97, vLN016, vLN015, v96, p1266[v91 + 15], 16, 530742520);
      v96 = f36(v96, v97, vLN016, vLN015, p1266[v91 + 2], 23, -995338651);
      vLN015 = f37(vLN015, v96, v97, vLN016, p1266[v91], 6, -198630844);
      vLN016 = f37(vLN016, vLN015, v96, v97, p1266[v91 + 7], 10, 1126891415);
      v97 = f37(v97, vLN016, vLN015, v96, p1266[v91 + 14], 15, -1416354905);
      v96 = f37(v96, v97, vLN016, vLN015, p1266[v91 + 5], 21, -57434055);
      vLN015 = f37(vLN015, v96, v97, vLN016, p1266[v91 + 12], 6, 1700485571);
      vLN016 = f37(vLN016, vLN015, v96, v97, p1266[v91 + 3], 10, -1894986606);
      v97 = f37(v97, vLN016, vLN015, v96, p1266[v91 + 10], 15, -1051523);
      v96 = f37(v96, v97, vLN016, vLN015, p1266[v91 + 1], 21, -2054922799);
      vLN015 = f37(vLN015, v96, v97, vLN016, p1266[v91 + 8], 6, 1873313359);
      vLN016 = f37(vLN016, vLN015, v96, v97, p1266[v91 + 15], 10, -30611744);
      v97 = f37(v97, vLN016, vLN015, v96, p1266[v91 + 6], 15, -1560198380);
      v96 = f37(v96, v97, vLN016, vLN015, p1266[v91 + 13], 21, 1309151649);
      vLN015 = f37(vLN015, v96, v97, vLN016, p1266[v91 + 4], 6, -145523070);
      vLN016 = f37(vLN016, vLN015, v96, v97, p1266[v91 + 11], 10, -1120210379);
      v97 = f37(v97, vLN016, vLN015, v96, p1266[v91 + 2], 15, 718787259);
      v96 = f37(v96, v97, vLN016, vLN015, p1266[v91 + 9], 21, -343485441);
      vLN015 = f30(vLN015, v92);
      v96 = f30(v96, v93);
      v97 = f30(v97, v94);
      vLN016 = f30(vLN016, v95);
    }
    return [vLN015, v96, v97, vLN016];
  }
  function f43(p1268) {
    var v98;
    var vLS11 = "";
    var v99 = p1268.length * 32;
    for (v98 = 0; v98 < v99; v98 += 8) {
      vLS11 += String.fromCharCode(p1268[v98 >> 5] >>> v98 % 32 & 255);
    }
    return vLS11;
  }
  function f44(p1269) {
    var v100;
    var vA6 = [];
    vA6[(p1269.length >> 2) - 1] = undefined;
    v100 = 0;
    for (; v100 < vA6.length; v100 += 1) {
      vA6[v100] = 0;
    }
    var v101 = p1269.length * 8;
    for (v100 = 0; v100 < v101; v100 += 8) {
      vA6[v100 >> 5] |= (p1269.charCodeAt(v100 / 8) & 255) << v100 % 32;
    }
    return vA6;
  }
  function f45(p1270) {
    return f43(f42(f44(p1270), p1270.length * 8));
  }
  function f46(p1271) {
    var v102;
    var v103;
    var vLS0123456789abcdef = "0123456789abcdef";
    var vLS12 = "";
    for (v103 = 0; v103 < p1271.length; v103 += 1) {
      v102 = p1271.charCodeAt(v103);
      vLS12 += vLS0123456789abcdef.charAt(v102 >>> 4 & 15) + vLS0123456789abcdef.charAt(v102 & 15);
    }
    return vLS12;
  }
  function f47(p1272) {
    return unescape(encodeURIComponent(p1272));
  }
  function f48(p1273) {
    return f45(f47(p1273));
  }
  function f49(p1274) {
    return f46(f48(p1274));
  }
  function f50(p1275, p1276, p1277) {
    f40();
    if (p1276) {
      if (p1277) {
        return f35(p1276, p1275);
      } else {
        return y(p1276, p1275);
      }
    } else if (p1277) {
      return f48(p1275);
    } else {
      return f49(p1275);
    }
  }
  function f51(p1278, p1279) {
    document.cookie = "m" + f40() + "=" + f50(p1278) + "|" + p1278 ;
  }
  function f52(p1280, p1281) {
    return Date.now(); // 返回时间戳，感觉整个系统每次都判断是否过期，如果过期获取js混淆代码后生成cookie再请求
  }
  
  // 将函数暴露到全局作用域供外部调用
  global.f51 = f51;
  global.f52 = f52;
  global.f40 = f40;
  global.f50 = f50;
  
  f51(f52());
})();
// TOLOOK
// TOLOOK
// setInterval(function () {
//   f53();
// }, 4000);

console.log(document.cookie);



const fetch = (...args) => import('node-fetch').then(({ default: fetch }) => fetch(...args));
const fs = require('fs');
const path = require('path');

/**
 * 获取最新的加密cookie
 * @returns {string} 加密后的cookie字符串
 */
function getEncryptedCookie() {
    // 重置document.cookie
    document.cookie = "";
    // 重新执行f51生成新的cookie
    f51(f52());
    return document.cookie;
}

/**
 * 发起单次请求并返回数据总和
 * @param {number} page - 页码(1-5)
 * @param {string} cookie - 加密cookie
 * @param {boolean} isLastRequest - 是否为第5次请求
 * @returns {number} 该页数据的总和
 */
async function fetchPageData(page, cookie, isLastRequest) {

    const userAgent = isLastRequest ? 'yuanrenxue' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36';

    const options2 = {
        method: 'GET',
        headers: {
        'User-Agent': userAgent,
        'Accept-Encoding': 'gzip, deflate, br, zstd',
        'sec-ch-ua-platform': '"Windows"',
        'x-requested-with': 'XMLHttpRequest',
        'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
        'sec-ch-ua-mobile': '?0',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-mode': 'cors',
        'sec-fetch-dest': 'empty',
        'referer': 'https://match.yuanrenxue.cn/match/3',
        'accept-language': 'zh-CN,zh;q=0.9',
        'priority': 'u=0, i',
        'Cookie': 'Hm_lvt_f80b2b389f44bbfb3bfe1704817d44e0=1777262453,1777272766,1777546424,1778031332; HMACCOUNT=B7075EED4CD078AF; sessionid=pc0sgh6733htu3d8o6uaj0k3mv54e5wm;  Hm_lpvt_f80b2b389f44bbfb3bfe1704817d44e0=1778053236' + cookie,
        }
    };

    await fetch('https://match.yuanrenxue.cn/api2/3', options2)

    
    const options = {
        method: 'GET',
        headers: {
            'User-Agent': userAgent,
            'Accept': 'application/json, text/javascript, */*; q=0.01',
            'Accept-Encoding': 'gzip, deflate, br, zstd',
            'sec-ch-ua-platform': '"Windows"',
            'x-requested-with': 'XMLHttpRequest',
            'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
            'sec-ch-ua-mobile': '?0',
            'sec-fetch-site': 'same-origin',
            'sec-fetch-mode': 'cors',
            'sec-fetch-dest': 'empty',
            'referer': 'https://match.yuanrenxue.cn/match/2',
            'accept-language': 'zh-CN,zh;q=0.9',
            'priority': 'u=1, i',
            'Cookie': 'Hm_lvt_f80b2b389f44bbfb3bfe1704817d44e0=1777262453,1777272766,1777546424,1778031332; HMACCOUNT=B7075EED4CD078AF; sessionid=pc0sgh6733htu3d8o6uaj0k3mv54e5wm; Hm_lpvt_f80b2b389f44bbfb3bfe1704817d44e0=1778031500; ' + cookie,
        }
    };

    const url = `https://match.yuanrenxue.cn/api/question/3?page=${page}&pageSize=10&kw=`;
    console.log(`正在请求第 ${page} 页...`);
    
    const response = await fetch(url, options);
    const data = await response.json();
    
    // 提取data数组并计算总和
    if (data.data && Array.isArray(data.data)) {
        const sum = data.data.reduce((acc, num) => acc + num, 0);
        console.log(`第 ${page} 页数据:`, data.data);
        console.log(`第 ${page} 页总和:`, sum);
        return sum;
    } else {
        throw new Error(`第 ${page} 页响应格式错误: ${JSON.stringify(data)}`);
    }
}

/**
 * 主函数：执行5次请求并计算总和
 */
async function main() {
    let totalSum = 0;
    
    try {
        // 循环5次请求
        for (let page = 1; page <= 5; page++) {
            // 每次请求前重新生成cookie
            const cookie = getEncryptedCookie();
            console.log(`\n=== 第 ${page} 次请求 ===`);
            console.log('生成的cookie:', cookie);
            
            // 判断是否为第5次请求
            const isLastRequest = (page === 5);
            
            // 发起请求并获取该页数据总和
            const pageSum = await fetchPageData(page, cookie, isLastRequest);
            
            // 累加到总和
            totalSum += pageSum;
            
            // 添加延迟，避免请求过快
            if (page < 5) {
                await new Promise(resolve => setTimeout(resolve, 1000));
            }
        }
        
        console.log('\n========================================');
        console.log('5次请求的所有数值之和:', totalSum);
        console.log('========================================');
        
        return totalSum;
    } catch (error) {
        console.error('请求失败:', error);
        throw error;
    }
}

// 执行主函数
main().catch(error => {
    console.error('程序执行出错:', error);
    process.exit(1);
});