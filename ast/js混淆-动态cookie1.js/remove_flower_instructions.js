const fs = require('fs');
const path = require('path');
const parser = require('@babel/parser');
const traverse = require('@babel/traverse').default;
const t = require('@babel/types');
const generator = require('@babel/generator').default;

/**
 * 花指令解混淆主函数
 * @param {string} sourceCode - 原始混淆代码
 * @returns {string} 解混淆后的代码
 */
function removeFlowerInstructions(sourceCode) {
    console.log('[Step 1] 解析源代码为AST...');
    const ast = parser.parse(sourceCode, {
        sourceType: 'script',
        allowReturnOutsideFunction: true
    });

    // 存储花指令映射关系
    const flowerInstructionMap = {};
    
    // 记录需要删除的节点路径
    const pathsToRemove = [];

    console.log('[Step 2] 收集花指令定义映射...');
    collectFlowerInstructions(ast, flowerInstructionMap, pathsToRemove);
    console.log(`  共收集到 ${Object.keys(flowerInstructionMap).length} 个花指令定义`);

    console.log('[Step 3] 开始替换花指令调用...');
    let iteration = 0;
    let replacedCount = 0;
    
    // 多次遍历直到没有更多花指令可替换（处理嵌套情况）
    do {
        iteration++;
        const count = replaceFlowerCalls(ast, flowerInstructionMap);
        replacedCount += count;
        console.log(`  第 ${iteration} 轮遍历: 替换了 ${count} 个花指令调用`);
        
        if (count === 0) {
            // 如果没有替换任何内容，尝试重新收集可能的新花指令
            console.log('  尝试重新收集花指令定义...');
            const oldSize = Object.keys(flowerInstructionMap).length;
            collectFlowerInstructions(ast, flowerInstructionMap, pathsToRemove);
            const newSize = Object.keys(flowerInstructionMap).length;
            console.log(`  花指令映射从 ${oldSize} 增加到 ${newSize}`);
            
            if (newSize > oldSize) {
                // 如果发现了新的花指令，继续下一轮替换
                continue;
            }
        }
        
        if (count === 0) break;
    } while (iteration < 15); // 最多15轮，防止无限循环

    console.log(`  总共替换了 ${replacedCount} 个花指令调用`);

    console.log('[Step 4] 清理花指令定义...');
    cleanupDefinitions(ast, pathsToRemove);

    console.log('[Step 5] 生成解混淆后的代码...');
    const result = generator(ast, {
        comments: true,
        jsescOption: { minimal: true }
    }, sourceCode);

    return result.code;
}

/**
 * 收集花指令定义
 * @param {Object} ast - AST树
 * @param {Object} map - 花指令映射表
 * @param {Array} pathsToRemove - 需要删除的路径列表
 */
function collectFlowerInstructions(ast, map, pathsToRemove) {
    // 第一遍：收集 vO.xxx = function(...) { return ... } 形式的定义
    traverse(ast, {
        AssignmentExpression(path) {
            const { left, right } = path.node;
            
            // 匹配 vO.xxx 或 vO2.xxx 或 vO3.xxx 等模式
            if (t.isMemberExpression(left) && 
                t.isIdentifier(left.object) && left.object.name.match(/^vO\d*$/) &&
                t.isFunctionExpression(right)) {
                
                const propName = left.property.name;
                const funcNode = right;
                
                // 解析函数体
                const instructionInfo = parseFunctionBody(funcNode);
                
                if (instructionInfo) {
                    map[propName] = instructionInfo;
                    console.log(`    发现花指令: ${propName} -> ${instructionInfo.type}`);
                }
            }
        }
    });
    
    // 第二遍：收集 vO.xxx = "string" 形式的字符串常量
    traverse(ast, {
        AssignmentExpression(path) {
            const { left, right } = path.node;
            
            if (t.isMemberExpression(left) && 
                t.isIdentifier(left.object) && left.object.name.match(/^vO\d*$/) &&
                t.isStringLiteral(right)) {
                
                const propName = left.property.name;
                map[propName] = {
                    type: 'string',
                    value: right.value
                };
                console.log(`    发现字符串常量: ${propName} = "${right.value}"`);
            }
        }
    });
    
    // 第三遍：收集对象属性中的花指令引用 vO10 = { AFaBq: vVO.Pgpbs }
    traverse(ast, {
        ObjectProperty(path) {
            const { key, value } = path.node;
            
            // 检查父节点是否是 vOxxx 对象的定义
            let parentObj = path.parentPath;
            while (parentObj && !t.isVariableDeclarator(parentObj) && !t.isAssignmentExpression(parentObj)) {
                parentObj = parentObj.parentPath;
            }
            
            if (!parentObj) return;
            
            // 匹配 { xxx: vVO.yyy } 形式
            if (t.isIdentifier(key) && 
                t.isMemberExpression(value) &&
                t.isIdentifier(value.object) && value.object.name.match(/^vVO\d*$/) &&
                t.isIdentifier(value.property)) {
                
                const propName = key.name;
                const refPropName = value.property.name;
                
                // 如果 vVO.yyy 是字符串常量，则记录这个别名
                if (map[refPropName] && map[refPropName].type === 'string') {
                    map[propName] = map[refPropName];
                    console.log(`    发现属性别名: ${propName} -> ${refPropName} = "${map[refPropName].value}"`);
                }
            }
        }
    });
}

/**
 * 解析函数体，提取花指令类型和参数映射
 * @param {Object} funcNode - 函数节点
 * @returns {Object|null} 花指令信息
 */
function parseFunctionBody(funcNode) {
    const params = funcNode.params.map(p => p.name);
    const body = funcNode.body;
    
    // 确保函数体只有一条return语句
    if (!t.isBlockStatement(body) || body.body.length !== 1) {
        return null;
    }
    
    const returnStmt = body.body[0];
    if (!t.isReturnStatement(returnStmt) || !returnStmt.argument) {
        return null;
    }
    
    const returnExpr = returnStmt.argument;
    
    // 类型1: 函数调用 return p1(p2, p3, ...)
    if (t.isCallExpression(returnExpr)) {
        const calleeName = returnExpr.callee.name;
        const calleeIndex = params.indexOf(calleeName);
        
        if (calleeIndex === -1) return null;
        
        // 检查所有参数是否都来自函数参数
        const argIndices = returnExpr.arguments.map(arg => {
            if (t.isIdentifier(arg)) {
                return params.indexOf(arg.name);
            }
            return -1;
        });
        
        if (argIndices.some(idx => idx === -1)) return null;
        
        return {
            type: 'call',
            calleeParamIndex: calleeIndex,
            argParamIndices: argIndices,
            paramCount: params.length
        };
    }
    
    // 类型2: 二元运算 return p1 + p2, return p1 - p2, 等
    if (t.isBinaryExpression(returnExpr)) {
        const leftName = returnExpr.left.name;
        const rightName = returnExpr.right.name;
        const leftIndex = params.indexOf(leftName);
        const rightIndex = params.indexOf(rightName);
        
        if (leftIndex === -1 || rightIndex === -1) return null;
        
        return {
            type: 'binary',
            operator: returnExpr.operator,
            leftParamIndex: leftIndex,
            rightParamIndex: rightIndex,
            paramCount: params.length
        };
    }
    
    // 类型3: 一元调用 return p1()
    if (t.isCallExpression(returnExpr) && returnExpr.arguments.length === 0) {
        const calleeName = returnExpr.callee.name;
        const calleeIndex = params.indexOf(calleeName);
        
        if (calleeIndex === -1) return null;
        
        return {
            type: 'unary_call',
            calleeParamIndex: calleeIndex,
            paramCount: params.length
        };
    }
    
    // 类型4: 比较运算 return p1 === p2, return p1 !== p2, 等
    if (t.isBinaryExpression(returnExpr) && 
        ['===', '!==', '<', '>', '<=', '>='].includes(returnExpr.operator)) {
        const leftName = returnExpr.left.name;
        const rightName = returnExpr.right.name;
        const leftIndex = params.indexOf(leftName);
        const rightIndex = params.indexOf(rightName);
        
        if (leftIndex === -1 || rightIndex === -1) return null;
        
        return {
            type: 'compare',
            operator: returnExpr.operator,
            leftParamIndex: leftIndex,
            rightParamIndex: rightIndex,
            paramCount: params.length
        };
    }
    
    return null;
}

/**
 * 替换花指令调用
 * @param {Object} ast - AST树
 * @param {Object} map - 花指令映射表
 * @returns {number} 替换数量
 */
function replaceFlowerCalls(ast, map) {
    let count = 0;
    
    traverse(ast, {
        // 处理函数调用: vVO.xxx(...) 或 vVO2.xxx(...) 等
        CallExpression(path) {
            const { callee, arguments: args } = path.node;
            
            // 匹配 vVO.xxx(...) 或 vVO2.xxx(...) 等形式
            if (!t.isMemberExpression(callee) || 
                !t.isIdentifier(callee.object) || !callee.object.name.match(/^vVO\d*$/)) {
                return;
            }
            
            const propName = callee.property.name;
            const instructionInfo = map[propName];
            
            if (!instructionInfo) return;
            
            // 根据类型进行替换
            let newNode = null;
            
            if (instructionInfo.type === 'call') {
                // 函数调用类型: vVO.AEOUV(f9, a, b, c) -> f9(a, b, c)
                const calleeArg = args[instructionInfo.calleeParamIndex];
                const newArgs = instructionInfo.argParamIndices.map(idx => args[idx]);
                
                newNode = t.callExpression(calleeArg, newArgs);
            } else if (instructionInfo.type === 'binary') {
                // 二元运算类型: vVO.DBwYa(a, b) -> a + b
                const left = args[instructionInfo.leftParamIndex];
                const right = args[instructionInfo.rightParamIndex];
                
                newNode = t.binaryExpression(
                    instructionInfo.operator,
                    left,
                    right
                );
            } else if (instructionInfo.type === 'unary_call') {
                // 一元调用类型: vVO.rlNtV(fn) -> fn()
                const calleeArg = args[instructionInfo.calleeParamIndex];
                
                newNode = t.callExpression(calleeArg, []);
            } else if (instructionInfo.type === 'compare') {
                // 比较运算类型: vVO.lGOlE(a, b) -> a === b
                const left = args[instructionInfo.leftParamIndex];
                const right = args[instructionInfo.rightParamIndex];
                
                newNode = t.binaryExpression(
                    instructionInfo.operator,
                    left,
                    right
                );
            }
            
            if (newNode) {
                path.replaceWith(newNode);
                count++;
                console.log(`      替换: vVO.${propName}(...) -> ${instructionInfo.type}`);
            }
        },
        
        // 处理成员表达式: vVO.xxx (属性访问)
        MemberExpression(path) {
            const { object, property } = path.node;
            
            // 匹配 vVO.xxx 或 vVO2.xxx 等形式
            if (!t.isIdentifier(object) || !object.name.match(/^vVO\d*$/) ||
                !t.isIdentifier(property)) {
                return;
            }
            
            const propName = property.name;
            const instructionInfo = map[propName];
            
            // 只处理字符串常量类型
            if (!instructionInfo || instructionInfo.type !== 'string') return;
            
            // 替换为字符串字面量
            const newNode = t.stringLiteral(instructionInfo.value);
            path.replaceWith(newNode);
            count++;
            console.log(`      替换属性: vVO.${propName} -> "${instructionInfo.value}"`);
        }
    });
    
    return count;
}

/**
 * 清理花指令定义
 * @param {Object} ast - AST树
 * @param {Array} pathsToRemove - 需要删除的路径列表
 */
function cleanupDefinitions(ast, pathsToRemove) {
    // 注意: pathsToRemove 在当前实现中未使用，因为traverse中不能直接删除
    // 我们采用另一种方式：遍历并标记要删除的属性
    
    const propsToRemove = new Set();
    
    traverse(ast, {
        AssignmentExpression(path) {
            const { left } = path.node;
            
            if (t.isMemberExpression(left) && 
                t.isIdentifier(left.object, { name: 'vO' }) &&
                t.isIdentifier(left.property)) {
                
                const propName = left.property.name;
                propsToRemove.add(propName);
            }
        }
    });
    
    // 删除 vO 对象中的花指令属性
    traverse(ast, {
        ObjectProperty(path) {
            const { key } = path.node;
            
            if (t.isIdentifier(key) && propsToRemove.has(key.name)) {
                path.remove();
                console.log(`    删除花指令定义: ${key.name}`);
            }
        }
    });
}

// 主执行流程
const inputPath = path.join(__dirname, 'source_code.js');
const outputPath = path.join(__dirname, 'source_code_deobfuscated.js');

console.log('='.repeat(60));
console.log('花指令解混淆工具启动');
console.log('='.repeat(60));
console.log(`输入文件: ${inputPath}`);
console.log(`输出文件: ${outputPath}`);
console.log('='.repeat(60));

try {
    // 读取源代码
    const sourceCode = fs.readFileSync(inputPath, 'utf8');
    console.log(`\n成功读取源代码 (${sourceCode.length} 字符)\n`);
    
    // 执行解混淆
    const deobfuscatedCode = removeFlowerInstructions(sourceCode);
    
    // 写入结果
    fs.writeFileSync(outputPath, deobfuscatedCode, 'utf8');
    console.log(`\n✓ 解混淆完成！结果已保存到: ${outputPath}`);
    console.log(`  输出文件大小: ${deobfuscatedCode.length} 字符`);
    
} catch (error) {
    console.error('\n✗ 发生错误:', error.message);
    console.error(error.stack);
    process.exit(1);
}
