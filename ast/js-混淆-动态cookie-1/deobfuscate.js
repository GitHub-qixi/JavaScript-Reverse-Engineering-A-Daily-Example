const parser = require("@babel/parser");      // 负责：把 JS 代码字符串 变成 AST 树
const traverse = require("@babel/traverse").default; // 负责：在树上到处乱逛，寻找特定的树枝
const generator = require("@babel/generator").default; // 负责：把修好的 AST 树 变回 JS 代码
const t = require("@babel/types");            // 负责：判断某个节点是不是"函数"或"变量"
const fs = require("fs");                     // 负责：读取和写入文件

// 1. 加载你的混淆代码文件
const jscode = fs.readFileSync("restored.js", "utf-8");

// 2. 将代码解析成 AST 树
const ast = parser.parse(jscode);

// 用于跟踪变量别名的映射表（例如: vVO -> vO）
const aliasMap = new Map();

// 用于存储找到的传声筒函数信息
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

        // 识别传声筒函数
        if (t.isFunctionExpression(right)) {
            const block = right.body.body;
            
            if (block.length === 1 && t.isReturnStatement(block[0])) { // 判断是不是返回语句
                const arg = block[0].argument;
                
                if (t.isCallExpression(arg) &&  // 判断是不是调用语句a()
                    t.isIdentifier(arg.callee) &&  // 判断是不是标识符a
                    right.params.length > 0 &&  // 需要有参数
                    t.isIdentifier(right.params[0]) && // 且参数是标识符
                    arg.callee.name === right.params[0].name) { // 直接拿着参数就调用
                    
                    let funcName = '';
                    if (t.isMemberExpression(left)) {
                        funcName = generator(left).code;
                    } else if (t.isIdentifier(left)) {
                        funcName = left.name;
                    }
                    
                    passthroughFunctions.push({
                        path: path,
                        funcName: funcName,
                        paramName: right.params[0].name
                    });
                }
            }
        }
    }
};

traverse(ast, collectionVisitor);

// 3. 第二遍：替换所有传声筒函数调用并删除定义
for (const funcInfo of passthroughFunctions) {
    const { path: funcPath, funcName } = funcInfo;
    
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
                // 找到 vVO.nnvtg(f13)，取出里面的参数 f13
                const realFunc = cPath.node.arguments[0];
                
                if (realFunc) {
                    // 把整个 vVO.nnvtg(f13) 替换成 f13()
                    cPath.replaceWith(t.callExpression(realFunc, []));
                }
            }
        }
    });
    
    // 删除传声筒函数的定义
    funcPath.remove();
}

// 4. 把处理完的树转回代码并保存
const { code } = generator(ast);
fs.writeFileSync("restored2.js", code);
console.log("搞定！请查看 restored.js");