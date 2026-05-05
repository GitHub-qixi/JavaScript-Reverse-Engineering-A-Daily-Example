const fs = require('fs');
const path = require('path');
const parser = require('@babel/parser');
const traverse = require('@babel/traverse').default;
const generator = require('@babel/generator').default;
const t = require('@babel/types');

/**
 * 死代码规则引擎 - 可扩展架构（改进版）
 * 核心思想：识别并保留有效代码，而非标记要删除的代码
 */

// 辅助函数：判断节点是否是混淆相关的标识符
function isObfuscationIdentifier(name) {
  return /^var_\d+$/.test(name);
}

// 辅助函数：判断节点是否有实际副作用（需要保留）
function hasSideEffect(node) {
  // console.log() 等内置函数调用
  if (t.isCallExpression(node)) {
    const callee = node.callee;
    if (t.isMemberExpression(callee) && 
        t.isIdentifier(callee.object) && 
        callee.object.name === 'console') {
      return true;
    }
    // 其他全局函数调用（如 alert, prompt 等）
    if (t.isIdentifier(callee) && !isObfuscationIdentifier(callee.name)) {
      return true;
    }
  }
  
  // 变量声明（非混淆模式）
  if (t.isVariableDeclaration(node)) {
    return node.declarations.some(decl => {
      if (t.isIdentifier(decl.id)) {
        return !isObfuscationIdentifier(decl.id.name);
      }
      return true;
    });
  }
  
  return false;
}

// 规则1: 移除包含无限循环的 IIFE
function removeInfiniteLoopIIFE(ast, state) {
  let modified = false;

  traverse(ast, {
    ExpressionStatement(path) {
      const node = path.node;
      if (t.isCallExpression(node.expression)) {
        const callee = node.expression.callee;
        if (t.isFunctionExpression(callee) || t.isArrowFunctionExpression(callee)) {
          const body = callee.body;
          
          // 检测无限循环模式
          let hasInfiniteLoop = false;
          
          const checkForInfiniteLoop = (node) => {
            if (!node) return;
            
            if (t.isWhileStatement(node)) {
              const test = node.test;
              // 检测 !![]
              if (t.isUnaryExpression(test) && test.operator === '!' &&
                  t.isUnaryExpression(test.argument) && test.argument.operator === '!') {
                hasInfiniteLoop = true;
              }
              // 检测 true
              if (t.isBooleanLiteral(test) && test.value === true) {
                hasInfiniteLoop = true;
              }
            }
            
            // 递归检查子节点
            for (const key in node) {
              const child = node[key];
              if (Array.isArray(child)) {
                child.forEach(checkForInfiniteLoop);
              } else if (child && typeof child === 'object' && child.type) {
                checkForInfiniteLoop(child);
              }
            }
          };
          
          checkForInfiniteLoop(body);

          if (hasInfiniteLoop) {
            path.remove();
            modified = true;
            console.log('[规则1] 移除包含无限循环的 IIFE');
          }
        }
      }
    },
  });

  return modified;
}

// 规则2: 移除所有 var_\d+ 模式的函数声明
function removeObfuscationFunctions(ast, state) {
  let modified = false;
  const functionsToRemove = [];

  // 第一遍：收集要移除的函数
  traverse(ast, {
    FunctionDeclaration(path) {
      if (path.node.id && isObfuscationIdentifier(path.node.id.name)) {
        functionsToRemove.push({ path, name: path.node.id.name });
      }
    },
  });

  // 第二遍：移除
  functionsToRemove.forEach(({ path, name }) => {
    path.remove();
    modified = true;
    console.log(`[规则2] 移除混淆函数: ${name}`);
  });

  return modified;
}

// 规则3: 移除所有 var_\d+ 模式的变量声明
function removeObfuscationVariables(ast, state) {
  let modified = false;
  const varsToRemove = [];

  // 第一遍：收集要移除的变量
  traverse(ast, {
    VariableDeclarator(path) {
      if (t.isIdentifier(path.node.id) && isObfuscationIdentifier(path.node.id.name)) {
        varsToRemove.push({ path, name: path.node.id.name });
      }
    },
  });

  // 第二遍：移除
  if (varsToRemove.length > 0) {
    traverse(ast, {
      VariableDeclaration(path) {
        const declarations = path.node.declarations;
        const remaining = declarations.filter(decl => {
          if (t.isIdentifier(decl.id) && isObfuscationIdentifier(decl.id.name)) {
            console.log(`[规则3] 移除混淆变量: ${decl.id.name}`);
            return false;
          }
          return true;
        });

        if (remaining.length === 0) {
          path.remove();
          modified = true;
        } else if (remaining.length < declarations.length) {
          path.node.declarations = remaining;
          modified = true;
        }
      },
    });
  }

  return modified;
}

// 规则4: 移除调用混淆变量的表达式语句
function removeObfuscationCalls(ast, state) {
  let modified = false;
  
  traverse(ast, {
    ExpressionStatement(path) {
      const expr = path.node.expression;
      
      // 检测: var_15()
      if (t.isCallExpression(expr) && t.isIdentifier(expr.callee)) {
        if (isObfuscationIdentifier(expr.callee.name)) {
          path.remove();
          modified = true;
          console.log(`[规则4] 移除混淆函数调用: ${expr.callee.name}()`);
        }
      }
      
      // 移除单独的字符串字面量
      if (t.isStringLiteral(expr)) {
        path.remove();
        modified = true;
      }
    },
    EmptyStatement(path) {
      path.remove();
      modified = true;
    },
  });
  
  return modified;
}

/**
 * 主处理函数
 */
function removeDeadCode(inputFile, outputFile) {
  console.log(`\n========== 开始处理: ${inputFile} ==========\n`);

  // 读取源文件
  const sourceCode = fs.readFileSync(inputFile, 'utf-8');

  // 解析为 AST
  const ast = parser.parse(sourceCode, {
    sourceType: 'script',
    allowReturnOutsideFunction: true,
  });

  console.log('AST 解析完成\n');

  // 定义规则列表（可扩展）
  const rules = [
    { name: '移除无限循环 IIFE', fn: removeInfiniteLoopIIFE },
    { name: '移除混淆函数', fn: removeObfuscationFunctions },
    { name: '移除混淆变量', fn: removeObfuscationVariables },
    { name: '移除混淆调用和空语句', fn: removeObfuscationCalls },
    // 在此处添加新规则...
  ];

  // 迭代应用规则，直到没有更多修改
  let maxIterations = 10;
  let iteration = 0;
  let hasChanges = true;

  while (hasChanges && iteration < maxIterations) {
    hasChanges = false;
    iteration++;
    console.log(`\n--- 第 ${iteration} 轮规则应用 ---`);

    for (const rule of rules) {
      const state = {};
      const modified = rule.fn(ast, state);
      if (modified) {
        hasChanges = true;
      }
    }
  }

  console.log(`\n共执行 ${iteration} 轮规则应用\n`);

  // 生成清理后的代码
  const output = generator(ast, {
    comments: false, // 移除注释
    compact: false,  // 保持可读性
  });

  // 写入输出文件
  const outputDir = path.dirname(outputFile);
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }

  fs.writeFileSync(outputFile, output.code, 'utf-8');
  console.log(`\n========== 处理完成 ==========`);
  console.log(`输出文件: ${outputFile}`);
  console.log(`\n清理后代码:\n${'='.repeat(50)}\n${output.code}\n${'='.repeat(50)}\n`);
}

// 执行处理
const inputFile = path.join(__dirname, 'lzltool_01_deob.js');
const outputFile = path.join(__dirname, '去除死代码.js');

removeDeadCode(inputFile, outputFile);
