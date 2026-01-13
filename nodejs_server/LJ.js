// 假设f是一个Uint16Array实例（逆向中常见的二进制数据载体）
const f = new Uint16Array([100, 200, 300]);
console.log(f.buffer); // 输出ArrayBuffer(6)，因为每个Uint16占2字节，3个元素共6字节