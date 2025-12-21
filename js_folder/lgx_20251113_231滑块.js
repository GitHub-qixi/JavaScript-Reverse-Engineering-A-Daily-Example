const fs = require("fs");
const path = require("path");

function getUintArray() {
    const wasmPath = path.join(__dirname, "wasm", "lgx_20251113_231.wasm");
    const buffer = fs.readFileSync(wasmPath);
    console.log("加载到内存成功");
    return buffer.buffer.slice(buffer.byteOffset, buffer.byteOffset + buffer.byteLength);
}

wasmImports = {
    a: {
        b: function () {
            return 1
        },
        c: function () {
            return Date.now()
        },
        d: function () {
        },
        a: function () {
        }
    }
};
wasmUintArray = getUintArray();
var o = {};
var a, r, i;
WebAssembly.instantiate(wasmUintArray, wasmImports).then(result => {
    o = result.instance.exports;
    a = o.e;
    r = a.buffer;
    i = new Uint8Array(r);
});
console.log("实例化成功")

var s = function (e) {
    console.log(o.g);
    return (s = o.g)(e)
};
let decoder = new TextDecoder("utf-8");

function c(e, t) {
    return e ? function (e, t, n) {
        for (var a = t + n, i = t; e[i] && !(i >= a);)
            ++i;
        if (i - t > 16 && e.buffer && decoder)
            return decoder.decode(e.subarray(t, i));
        for (var r = ""; t < i;) {
            var c = e[t++];
            if (128 & c) {
                var s = 63 & e[t++];
                if (192 != (224 & c)) {
                    var d = 63 & e[t++];
                    if ((c = 224 == (240 & c) ? (15 & c) << 12 | s << 6 | d : (7 & c) << 18 | s << 12 | d << 6 | 63 & e[t++]) < 65536)
                        r += String.fromCharCode(c);
                    else {
                        var p = c - 65536;
                        r += String.fromCharCode(55296 | p >> 10, 56320 | 1023 & p)
                    }
                } else
                    r += String.fromCharCode((31 & c) << 6 | s)
            } else
                r += String.fromCharCode(c)
        }
        return r
    }(i, e, t) : ""
}

var t = {};
t._pp = function (e, t, n, a, i, r, c, s, d, p, u) {
    return o.j(e, t, n, a, i, r, c, s, d, p, u)
};
t._free = function (e) {
    return o.i(e)
};
t.stringToNewUTF8 = function (e) {
    var t = function (e) {
        for (var t = 0, n = 0; n < e.length; ++n) {
            var a = e.charCodeAt(n);
            a <= 127 ? t++ : a <= 2047 ? t += 2 : a >= 55296 && a <= 57343 ? (t += 4,
                ++n) : t += 3
        }
        return t
    }(e) + 1
        , n = s(t);
    return n && function (e, t, n) {
        (function (e, t, n, a) {
                if (!(a > 0))
                    return 0;
                for (var i = n, r = n + a - 1, o = 0; o < e.length; ++o) {
                    var c = e.charCodeAt(o);
                    if (c >= 55296 && c <= 57343)
                        c = 65536 + ((1023 & c) << 10) | 1023 & e.charCodeAt(++o);
                    if (c <= 127) {
                        if (n >= r)
                            break;
                        t[n++] = c
                    } else if (c <= 2047) {
                        if (n + 1 >= r)
                            break;
                        t[n++] = 192 | c >> 6,
                            t[n++] = 128 | 63 & c
                    } else if (c <= 65535) {
                        if (n + 2 >= r)
                            break;
                        t[n++] = 224 | c >> 12,
                            t[n++] = 128 | c >> 6 & 63,
                            t[n++] = 128 | 63 & c
                    } else {
                        if (n + 3 >= r)
                            break;
                        t[n++] = 240 | c >> 18,
                            t[n++] = 128 | c >> 12 & 63,
                            t[n++] = 128 | c >> 6 & 63,
                            t[n++] = 128 | 63 & c
                    }
                }
                t[n] = 0
            }
        )(e, i, t, n)
    }(e, n, t),
        n
};
t.UTF8ToString = c;

let b = t._pp;
let k = t.stringToNewUTF8;
let E = t.UTF8ToString;

function getbx_pp(params) {
    var C = b(params.l, params.i, k(params.q), k(params.t), k(params.f), k(params.k), k(params.enc), k("1"), k("1"), k(""), 3000);
    return E(C)
}

// 简化版：返回Promise，支持获取加密结果
function jiami(pp) {
  // 返回Promise，等待异步加密完成
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      try {
        // 执行加密，获取结果
        const result = getbx_pp(pp);
        resolve(result); // 成功：返回加密结果
      } catch (err) {
        reject(err.message); // 失败：返回错误信息
      }
    }, 300);
  });
}

// 导出供外部使用（适配浏览器/Node.js）

module.exports = jiami;

// jiami("1c036b7f4a0c4d2137689b5e2c286e863147224b4a791e66ab699489b9a1ad7804b00fb10d1d19aa55fbbd5695e37138")
//   .then(result => {
//     console.log('加密结果：', result); // 拿到最终结果
//   })
//   .catch(error => {
//     console.error('加密失败：', error);
//   });