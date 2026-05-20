const fs = require('fs');
const path = require('path');
const parser = require('@babel/parser');
const traverse = require('@babel/traverse').default;
const t = require('@babel/types');
const generator = require('@babel/generator').default;

/**
 * AST反混淆模板
 * 使用方法：
 * 1. 将需要反混淆的JS代码保存为文件
 * 2. 修改下面的sourceCode变量指向该文件路径
 * 3. 在traverse中添加你的反混淆逻辑
 * 4. 运行此脚本
 */

// 读取源代码
const sourceFilePath = './source_code.js'; // 修改为你的源文件路径
const sourceCode = fs.readFileSync(sourceFilePath, 'utf-8');

// 解析代码为AST
const ast = parser.parse(sourceCode);

// 定义反混淆规则
const deobfuscationRules = {
    // 示例：移除console语句
    removeConsole: false,
    
    // 示例：简化字符串连接
    simplifyStringConcatenation: false,
    
    // 添加更多规则...
};

// 遍历AST并应用反混淆规则
traverse(ast, {
    // 在这里添加你的反混淆逻辑
    // 例如：移除调试器语句
    DebuggerStatement(path) {
        console.log('发现DebuggerStatement，正在移除...');
        path.remove();
    },
    
    // 例如：处理字符串数组解密
    StringLiteral(path) {
        // 在这里处理字符串字面量
    },
    
    // 例如：处理数字表达式计算
    BinaryExpression(path) {
        if (t.isNumericLiteral(path.node.left) && t.isNumericLiteral(path.node.right)) {
            const result = eval(`${path.node.left.value} ${path.node.operator} ${path.node.right.value}`);
            path.replaceWith(t.numericLiteral(result));
        }
    },
    
    // 添加更多转换规则...
});

// 生成反混淆后的代码
const output = generator(ast, {
    comments: false, // 是否保留注释
    jsescOption: { minimal: true }, // 最小化转义
}, sourceCode);

// 输出结果
const outputFile = './deobfuscated_output.js';
fs.writeFileSync(outputFile, output.code, 'utf-8');
console.log(`反混淆完成，结果已保存到: ${outputFile}`);
console.log(`原始代码长度: ${sourceCode.length} 字符`);
console.log(`处理后代码长度: ${output.code.length} 字符`);
