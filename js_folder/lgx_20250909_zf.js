// module.exports = async function main(data) {
//     "use strict";
//     const encoder = new TextEncoder();
//
//     function hexEncode(buffer) {
//         return [...new Uint8Array(buffer)].map(byte => byte.toString(16).padStart(2, "0")).join("");
//     }
//
//     async function computeHash(text, number, algorithm) {
//         if (typeof crypto === "undefined" || !("subtle" in crypto) || !("digest" in crypto.subtle)) {
//             throw new Error("Web Crypto is not available. Secure context is required.");
//         }
//         return hexEncode(await crypto.subtle.digest(algorithm.toUpperCase(), encoder.encode(text + number)));
//     }
//
//     async function findMatchingNumber(challenge, salt, algorithm, maxNumber, startNumber = 0) {
//         const startTime = Date.now();
//
//         for (let i = startNumber; i <= maxNumber; i++) {
//             const hash = await computeHash(salt, i, algorithm);
//             if (hash === challenge) {
//                 return {
//                     number: i,
//                     took: Date.now() - startTime
//                 };
//             }
//         }
//
//         return null;
//     }
//
//     // Use the passed-in data as the input
//     const input = data;
//
//     try {
//         const result = await findMatchingNumber(
//             input.challenge,
//             input.salt,
//             input.algorithm,
//             input.maxnumber
//         );
//
//         return JSON.stringify({
//             algorithm: input.algorithm,
//             challenge: input.challenge,
//             number: result.number,
//             salt: input.salt,
//             took: result.took
//         });
//     } catch (error) {
//         console.error("Error:", error.message);
//         throw error;
//     }
// }


const crypto = require('crypto');

/**
 * 完美还原 altcha 逻辑的求解器
 */
module.exports = function solveAltcha(payload) {
    const { algorithm, challenge, salt, maxnumber} = payload;

    console.log(`🚀 开始破解 Altcha 挑战...`);
    console.log(`算法: ${algorithm}`);
    console.log(`盐值: ${salt}`);
    console.log(`目标: ${challenge}`);

    const startTime = Date.now();
    const algo = algorithm.toLowerCase().replace('-', ''); // 将 SHA-256 转为 sha256

    // 对应原代码中的循环范围: for (let c = l; c <= n; c += 1)
    for (let n = 0; n <= maxnumber; n++) {
        // 核心拼接逻辑: salt + number
        const dataToHash = salt + n;
        const hash = crypto.createHash(algo).update(dataToHash).digest('hex');

        if (hash === challenge) {
            const duration = Date.now() - startTime;
            return JSON.stringify({
                algorithm: algorithm,
                challenge: challenge,
                number: n,
                salt: salt,
                took: duration
            });
        }
    }

    return false
}

// // 你提供的真实数据
// const task = {
//     "algorithm": "SHA-256",
//     "challenge": "18bded3a36520c4f204baf4befa6c6162e764620976ab4980b2b3a4191169b81",
//     "maxnumber": 450000,
//     "salt": "33ecc45f264c0a1e405eca36&",
//     "signature": "d420af5cff55b79aa378a353ec4416bcbce060726f69f61eda3c8718c9b3a24d"
// };
//
// const result = solveAltcha(task);
//
// if (result) {
//     console.log(`\n✅ 破解成功！`);
//     console.log('返回结果为：',result)
// } else {
//     console.log(`\n❌ 破解失败，请检查数据或拼接方式。`);
// }