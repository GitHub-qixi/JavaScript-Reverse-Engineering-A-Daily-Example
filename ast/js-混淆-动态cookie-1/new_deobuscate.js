const parser = require("@babel/parser");      // 负责：把 JS 代码字符串 变成 AST 树
const traverse = require("@babel/traverse").default; // 负责：在树上到处乱逛，寻找特定的树枝
const generator = require("@babel/generator").default; // 负责：把修好的 AST 树 变回 JS 代码
const t = require("@babel/types");            // 负责：判断某个节点是不是"函数"或"变量"
const fs = require("fs");                     // 负责：读取和写入文件

// 1. 加载你的混淆代码文件
const jscode = fs.readFileSync("./python_folder/lgx_20260427_js-混淆-动态cookie-1.js", "utf-8");

// 2. 将代码解析成 AST 树
const ast = parser.parse(jscode);

// 用于跟踪变量别名的映射表（例如: vVO -> vO）
const aliasMap = new Map();

// 用于存储找到的传声筒函数信息（包含运算符）
const passthroughFunctions = [];

// 第一遍：收集所有变量别名信息和传声筒函数
const collectionVisitor = {
    VariableDeclarator(path) {
        const { id, init } = path.node;
        
        // 检测 var vVO = vO 这种形式的赋值,会将所有的这中赋值都存了
        if (t.isIdentifier(id) && t.isIdentifier(init)) {
            aliasMap.set(id.name, init.name);
        }
    },
    
    AssignmentExpression(path) {
        const { left, right } = path.node;

        // 识别传声筒函数 - 处理二元运算花指令（如: return p333 + p334）
        if (t.isFunctionExpression(right)) {
            const block = right.body.body;
            
            if (block.length === 1 && t.isReturnStatement(block[0])) { // 判断是不是返回语句
                const arg = block[0].argument;
                
                // 检测二元表达式: return param1 operator param2
                if (t.isBinaryExpression(arg) &&
                    t.isIdentifier(arg.left) &&
                    t.isIdentifier(arg.right) &&
                    right.params.length >= 2 &&
                    right.params[0].name === arg.left.name &&
                    right.params[1].name === arg.right.name) {
                    
                    let funcName = '';
                    if (t.isMemberExpression(left)) {
                        funcName = generator(left).code;
                    } else if (t.isIdentifier(left)) {
                        funcName = left.name;
                    }
                    
                    passthroughFunctions.push({
                        path: path,
                        funcName: funcName,
                        operator: arg.operator, // 保存运算符（如 '+', '-', '*', '/' 等）
                        params: right.params.map(p => p.name)
                    });
                }
            }
        }
    }
};

traverse(ast, collectionVisitor);

// 3. 第二遍：替换所有传声筒函数调用并删除定义
for (const funcInfo of passthroughFunctions) {
    const { path: funcPath, funcName, operator } = funcInfo;
    
    // 直接在整個AST上查找并替换调用
    traverse(ast, {
        CallExpression(cPath) {
            const callee = cPath.node.callee;
            let calleeName = '';
            
            if (t.isMemberExpression(callee)) {
                calleeName = generator(callee).code;
            } else if (t.isIdentifier(callee)) {
                calleeName = callee.name;
            }
            
            // 提取函数名部分（如从 "vVO.nnvtg" 提取 "nnvtg"）
            const targetFuncName = funcName.includes('.') ? funcName.split('.').pop() : funcName;
            
            // 检查是否匹配，考虑别名情况
            let isMatch = false;
            if (calleeName.endsWith(targetFuncName)) {
                isMatch = true;
            } else {
                // 检查是否是别名调用，例如 vVO.nnvtg 对应 vO.nnvtg
                for (const [alias, original] of aliasMap.entries()) {
                    const aliasCallee = calleeName.replace(new RegExp(`^${alias}\\.`), `${original}.`);
                    if (aliasCallee.endsWith(targetFuncName)) {
                        isMatch = true;
                        break;
                    }
                }
            }
            
            if (isMatch) {
                // 找到 vVO.CrRsH(1, 2)，取出里面的两个参数
                const args = cPath.node.arguments;
                
                if (args.length === 2) {
                    // 创建二元表达式节点：param1 operator param2
                    // 例如：1 + 2 或 a - b
                    const binaryNode = t.binaryExpression(
                        operator,  // 使用从函数定义中提取的运算符（不写死）
                        args[0],   // 左操作数
                        args[1]    // 右操作数
                    );
                    
                    // 把整个函数调用替换为二元表达式
                    cPath.replaceWith(binaryNode);
                }
            }
        }
    });
    
    // 删除传声筒函数的定义
    funcPath.remove();
}

// 4. 把处理完的树转回代码并保存
const { code } = generator(ast);
fs.writeFileSync("restored.js", code);
console.log("搞定！请查看 restored.js");