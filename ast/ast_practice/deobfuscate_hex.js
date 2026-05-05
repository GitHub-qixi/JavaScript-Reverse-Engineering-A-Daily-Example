const fs = require('fs');
const path = require('path');
const parser = require('@babel/parser');
const traverse = require('@babel/traverse').default;
const generator = require('@babel/generator').default;
const t = require('@babel/types');

/**
 * AST 解混淆工具 - 十六进制变量名替换
 * @param {string} sourceCode - 原始 JavaScript 代码
 * @returns {string} 解混淆后的代码
 */
function deobfuscateHexVariables(sourceCode) {
    // 解析源代码为 AST
    const ast = parser.parse(sourceCode, {
        sourceType: 'module',
        plugins: []
    });

    const ast2 = parser.parse(sourceCode);

    // 收集所有十六进制命名的变量
    const hexVarMap = new Map();
    let counter = 0;

    // 生成语义化变量名的函数
    function generateSemanticName(originalName) {
        // 根据变量使用上下文生成有意义的名称
        // 这里使用简单的计数器方式，实际项目中可以根据作用域和用途优化
        return `var_${counter++}`;
    }

    // 第一次遍历：收集所有十六进制变量名
    traverse(ast2, {
        Identifier(path) {
            const name = path.node.name;
            // 匹配 _0x[0-9a-f]+ 模式的变量名
            if (/^_0x[0-9a-fA-F]+$/.test(name) && !hexVarMap.has(name)) {
                hexVarMap.set(name, generateSemanticName(name));
            }
        }
    });

    console.log('发现十六进制变量数量:', hexVarMap.size);
    console.log('变量映射表:', Object.fromEntries(hexVarMap));

    // 第二次遍历：替换所有十六进制变量名和十六进制数值
    traverse(ast, {
        // 替换十六进制变量名
        Identifier(path) {
            const name = path.node.name;
            if (hexVarMap.has(name)) {
                path.node.name = hexVarMap.get(name);
            }
        },
        // 替换十六进制数值为十进制
        NumericLiteral(path) {
            const value = path.node.value;
            // 清除 extra.raw 和 extra.rawValue，强制 generator 以十进制输出
            if (path.node.extra) {
                delete path.node.extra.raw;
                delete path.node.extra.rawValue;
            }
        }
    });

    // 生成解混淆后的代码
    const output = generator(ast, {
        comments: true,
        jsescOption: {
            minimal: true
        }
    }, sourceCode);

    return output.code;
}

/**
 * 主函数：读取文件、解混淆、写入新文件
 */
function main() {
    const inputFilePath = path.join(__dirname, 'lzltool_01.js');
    const outputFilePath = path.join(__dirname, 'lzltool_01_deob.js');

    console.log('开始处理文件:', inputFilePath);

    // 读取源文件
    const sourceCode = fs.readFileSync(inputFilePath, 'utf-8');
    
    // 执行解混淆
    const deobfuscatedCode = deobfuscateHexVariables(sourceCode);
    
    // 写入解混淆后的文件
    fs.writeFileSync(outputFilePath, deobfuscatedCode, 'utf-8');
    
    console.log('解混淆完成，输出文件:', outputFilePath);
    console.log('文件大小:', deobfuscatedCode.length, '字符');
}

// 执行主函数
main();
