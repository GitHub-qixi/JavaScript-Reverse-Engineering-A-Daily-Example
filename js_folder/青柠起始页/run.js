
import CryptoJS from 'crypto-js';
import { JSEncrypt } from './JSEncrypt.js';

const Ym = '-----BEGIN PUBLIC KEY-----\nMIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQCxKxfpmroVBhtUjwoLK64188R7\nBsh+sCZTdH+zeu8OLR6tg/FHn7vIc0urqQ/lv8+gvmgbZ549BV80iOpXj/2vgpaj\nvvkKJN6qgU0LLaoCEmZeJA79caY5Cym/qAS5VHRhzX4aHNinZtiwPUfaJwpW+4U2\nh3xPsg5Wpd0CJDAtQwIDAQAB\n-----END PUBLIC KEY-----'


// 假设MD5实现已正确挂载到CryptoJS对象
function Kd(input) {
    // 使用CryptoJS.MD5生成哈希值，并转换为十六进制字符串
    return CryptoJS.MD5(input).toString(CryptoJS.enc.Hex);
}

// 示例加密流程
const r = new JSEncrypt();
r.setPublicKey(Ym); // Ym是公钥字符串
const o = Date.now().toString();
const a = Kd('123456'); // 调用Kd函数进行MD5编码
console.log(o);
console.log(a);
const encrypted = r.encrypt(a + o); // 拼接并加密
console.log(encrypted);