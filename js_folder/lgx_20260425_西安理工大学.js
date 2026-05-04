/**
 * 西安理工大学教务系统登录加密
 * 加密算法：将账号密码与scode、sxh进行交错拼接
 */

/**
 * 对账号密码进行加密编码
 * @param {Object} params - 参数对象
 * @param {string} params.userAccount - 用户账号
 * @param {string} params.userPassword - 用户密码
 * @param {string} params.scode - 从服务器获取的scode
 * @param {string} params.sxh - 从服务器获取的sxh
 * @returns {string} 加密后的encoded字符串
 */
module.exports = function encodeCredentials(params) {
    const { userAccount, userPassword, scode, sxh } = params;
    
    if (!userAccount || !userPassword || !scode || !sxh) {
        throw new Error('缺少必要参数: userAccount, userPassword, scode, sxh');
    }
    
    var code = userAccount + "%%%" + userPassword;
    var encoded = "";
    
    for (var i = 0; i < code.length; i++) {
        if (i < 20) {
            encoded = encoded + code.substring(i, i + 1) + scode.substring(0, parseInt(sxh.substring(i, i + 1)));
            scode = scode.substring(parseInt(sxh.substring(i, i + 1)), scode.length);
        } else {
            encoded = encoded + code.substring(i, code.length);
            i = code.length;
        }
    }
    
    return encoded;
}

// 测试代码（可选）
// const result = encodeCredentials({
//     userAccount: "12345",
//     userPassword: "12345",
//     scode: "ABCDEFG1234567890",
//     sxh: "1234567890123456"
// });
// console.log("加密结果:", result);
