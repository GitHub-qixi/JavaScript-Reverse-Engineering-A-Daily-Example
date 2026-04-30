const parser = require("@babel/parser");
const traverse = require("@babel/traverse").default;
const generator = require("@babel/generator").default;
const t = require("@babel/types");
const fs = require("fs");

// ==================== 配置区域 ====================
const INPUT_FILE = "../../python_folder/lgx_20260427_js-混淆-动态cookie-1.js";
const OUTPUT_FILE = "../../restored.js";

// ==================== 数据存储 ====================
// 别名映射表: { vVO: 'vO', vVO2: 'vO2', ... }
const aliasMap = new Map();

// 传声筒函数信息数组
const passthroughFunctions = [];

// ==================== 工具函数 ====================

/**
 * 获取 MemberExpression 或 Identifier 的完整名称
 * 例如: vO.zmyKs -> "vO.zmyKs", vO3.QmMyI -> "vO3.QmMyI"
 */
function getNodeName(node) {
    if (t.isIdentifier(node)) {
        return node.name;
    } else if (t.isMemberExpression(node)) {
        const obj = getNodeName(node.object);
        const prop = node.property.name;
        return `${obj}.${prop}`;
    }
    return '';
}

/**
 * 解析完整名称，返回 [对象名, 属性名]
 * 例如: "vO.zmyKs" -> ["vO", "zmyKs"]
 */
function parseFullName(fullName) {
    const lastDot = fullName.lastIndexOf('.');
    if (lastDot === -1) {
        return [null, fullName];
    }
    return [fullName.substring(0, lastDot), fullName.substring(lastDot + 1)];
}

/**
 * 检查两个名称是否匹配（考虑别名）
 */
function isNameMatch(calleeName, targetName) {
    // 直接匹配
    if (calleeName === targetName) return true;
    
    // 提取属性名部分进行比较
    const [, calleeProp] = parseFullName(calleeName);
    const [, targetProp] = parseFullName(targetName);
    
    if (calleeProp === targetProp) return true;
    
    // 检查别名情况
    for (const [alias, original] of aliasMap.entries()) {
        const resolvedCallee = calleeName.replace(new RegExp(`^${alias}\\.`), `${original}.`);
        if (resolvedCallee === targetName) return true;
        
        const [, resolvedProp] = parseFullName(resolvedCallee);
        if (resolvedProp === targetProp) return true;
    }
    
    return false;
}

// ==================== 第一遍遍历：收集信息 ====================

const collectionVisitor = {
    // 收集变量别名
    VariableDeclarator(path) {
        const { id, init } = path.node;
        if (t.isIdentifier(id) && t.isIdentifier(init)) {
            aliasMap.set(id.name, init.name);
            console.log(`[Alias] ${id.name} -> ${init.name}`);
        }
    },
    
    // 收集赋值表达式中的传声筒函数
    AssignmentExpression(path) {
        const { left, right } = path.node;
        
        // 只处理函数表达式赋值
        if (!t.isFunctionExpression(right) && !t.isArrowFunctionExpression(right)) {
            return;
        }
        
        const funcNode = right;
        const block = funcNode.body.body;
        
        // 必须是单条 return 语句
        if (block.length !== 1 || !t.isReturnStatement(block[0])) {
            return;
        }
        
        const retArg = block[0].argument;
        const params = funcNode.params.map(p => p.name);
        
        let funcInfo = null;
        
        // 模式1: 二元运算花指令 return p1 op p2
        if (t.isBinaryExpression(retArg) &&
            t.isIdentifier(retArg.left) &&
            t.isIdentifier(retArg.right) &&
            params.length >= 2 &&
            retArg.left.name === params[0] &&
            retArg.right.name === params[1]) {
            
            funcInfo = {
                type: 'binary',
                operator: retArg.operator,
                paramName: getNodeName(left),
                path: path
            };
        }
        // 模式2: 一元调用花指令 return fn(p)
        else if (t.isCallExpression(retArg) &&
                 retArg.arguments.length === 1 &&
                 t.isIdentifier(retArg.callee) &&
                 t.isIdentifier(retArg.arguments[0]) &&
                 params.length >= 1 &&
                 retArg.arguments[0].name === params[0]) {
            
            funcInfo = {
                type: 'unary_call',
                calleeName: retArg.callee.name,
                paramName: getNodeName(left),
                path: path
            };
        }
        // 模式3: 多参数调用花指令 return fn(p1, p2, ..., pn)
        // 其中 fn 是第一个参数，其余参数作为 fn 的参数
        else if (t.isCallExpression(retArg) &&
                 retArg.arguments.length >= 1 &&
                 t.isIdentifier(retArg.callee) &&
                 params.length >= retArg.arguments.length + 1 &&
                 retArg.callee.name === params[0] &&
                 retArg.arguments.every((arg, idx) => 
                     t.isIdentifier(arg) && arg.name === params[idx + 1])) {
            
            funcInfo = {
                type: 'multi_call',
                calleeParamIndex: 0,  // callee 是第几个参数
                paramCount: retArg.arguments.length,
                paramName: getNodeName(left),
                path: path
            };
        }
        
        if (funcInfo) {
            passthroughFunctions.push(funcInfo);
            console.log(`[Passthrough] ${funcInfo.paramName} (${funcInfo.type})`);
        }
    }
};

console.log("\n========== 开始第一遍遍历：收集信息 ==========\n");
const jscode = fs.readFileSync(INPUT_FILE, "utf-8");
const ast = parser.parse(jscode);
traverse(ast, collectionVisitor);

console.log(`\n收集到 ${aliasMap.size} 个别名`);
console.log(`收集到 ${passthroughFunctions.length} 个传声筒函数\n`);

// ==================== 第二遍遍历：替换传声筒函数 ====================

console.log("========== 开始第二遍遍历：替换传声筒函数 ==========\n");

for (const funcInfo of passthroughFunctions) {
    const { type, paramName, path: funcPath } = funcInfo;
    
    // 在整棵 AST 上查找并替换调用
    traverse(ast, {
        CallExpression(callPath) {
            const callee = callPath.node.callee;
            const calleeName = getNodeName(callee);
            
            // 检查是否匹配目标函数
            if (!isNameMatch(calleeName, paramName)) {
                return;
            }
            
            const args = callPath.node.arguments;
            let replacement = null;
            
            if (type === 'binary' && args.length === 2) {
                // 替换为二元表达式: arg1 operator arg2
                replacement = t.binaryExpression(
                    funcInfo.operator,
                    args[0],
                    args[1]
                );
            } else if (type === 'unary_call' && args.length === 1) {
                // 替换为一元调用: callee(arg)
                replacement = t.callExpression(
                    t.identifier(funcInfo.calleeName),
                    args
                );
            } else if (type === 'multi_call' && args.length === funcInfo.paramCount + 1) {
                // 替换为多参数调用: args[0](args[1], args[2], ...)
                // 第一个参数是被调用的函数，其余是参数
                replacement = t.callExpression(
                    args[0],
                    args.slice(1)
                );
            }
            
            if (replacement) {
                callPath.replaceWith(replacement);
                console.log(`[Replaced] ${calleeName}(${args.length} args) -> ${type}`);
            }
        }
    });
    
    // 删除传声筒函数定义
    funcPath.remove();
    console.log(`[Removed] ${paramName}\n`);
}

// ==================== 第三遍遍历：清理反调试代码 ====================

console.log("========== 开始第三遍遍历：清理反调试代码 ==========\n");

let debuggerCount = 0;
let consoleCount = 0;

traverse(ast, {
    // 删除 debugger 语句
    DebuggerStatement(path) {
        path.remove();
        debuggerCount++;
    },
    
    // 删除 console.log 调用
    CallExpression(path) {
        const callee = path.node.callee;
        if (t.isMemberExpression(callee) &&
            t.isIdentifier(callee.object) &&
            callee.object.name === 'console' &&
            t.isIdentifier(callee.property) &&
            callee.property.name === 'log') {
            path.remove();
            consoleCount++;
        }
    },
    
    // 删除 while(true) { debugger; } 无限循环
    WhileStatement(path) {
        const { test, body } = path.node;
        if (t.isBooleanLiteral(test) && test.value === true &&
            t.isBlockStatement(body) &&
            body.body.length === 1 &&
            t.isDebuggerStatement(body.body[0])) {
            path.remove();
            console.log('[Removed] while(true) { debugger; }');
        }
    }
});

console.log(`删除了 ${debuggerCount} 个 debugger 语句`);
console.log(`删除了 ${consoleCount} 个 console.log 调用\n`);

// ==================== 生成输出文件 ====================

console.log("========== 生成输出文件 ==========\n");
const { code } = generator(ast, {
    comments: false,  // 移除注释
    compact: false,   // 保持格式化
    jsescOption: { minimal: true }
});

fs.writeFileSync(OUTPUT_FILE, code);
console.log(`✅ 完成！请查看 ${OUTPUT_FILE}`);
console.log(`原始文件大小: ${(fs.statSync(INPUT_FILE).size / 1024).toFixed(2)} KB`);
console.log(`输出文件大小: ${(fs.statSync(OUTPUT_FILE).size / 1024).toFixed(2)} KB`);
