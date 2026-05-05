const parse = require("@babel/parser");
const traverse = require("@babel/traverse").default;
const generator = require("@babel/generator").default;
const fs = require("fs");
const t = require("@babel/types");
const { identifier } = require("@babel/types");
const path = require('path');

let counter = 0;
/**
 *
 * @param {string} originalName 原始混淆过后的名字
 * @returns {string} 变量名字
 */
function generateSemanticName(originalName) {
  // 根据变量使用上下文生成有意义的名称
  // 这里使用简单的计数器方式，实际项目中可以根据作用域和用途优化
  return `var_${counter++}`;
}

/**
 * 去除十六进制混淆变量名和数值
 *
 * @param {Object} ast - Babel AST 抽象语法树对象
 * @returns {string} 生成的代码字符串
 *
 * @example
 * const ast = parser.parse(sourceCode);
 * const output = untie_sixteen_name(ast);
 */
function untie_sixteen_name(ast) {
  // 重置计数器，确保每次调用从0开始
  counter = 0;
  const hexVarMap = new Map();

  // 第一步：收集所有十六进制变量名并建立映射关系
  traverse(ast, {
    Identifier(path) {
      const name = path.node.name;
      // 只处理十六进制格式的变量名（如 _0x13dd）
      if (/^_0x[0-9a-fA-F]+$/.test(name)) {
        if (!hexVarMap.has(name)) {
          hexVarMap.set(name, generateSemanticName());
        }
      }
    },
  });

  console.log("总共需要重命名的变量数量：", hexVarMap.size);

  // 第二步：替换所有十六进制变量名为语义化名称
  traverse(ast, {
    Identifier(path) {
      const name = path.node.name;
      if (hexVarMap.has(name)) {
        path.node.name = hexVarMap.get(name);
      }
    },
  });

  // 第三步：替换十六进制数值为十进制表示
  traverse(ast, {
    NumericLiteral(path) {
      const value = path.node.value;
      // 清除 extra.raw 和 extra.rawValue，强制 generator 以十进制输出
      if (path.node.extra) {
        delete path.node.extra.raw;
        delete path.node.extra.rawValue;
      }
    },
  });

  // 第四步：生成代码
  const output = generator(
    ast,
    {
      comments: true,
      jsescOption: {
        minimal: true,
      },
    }
  );
  return output.code;
}
/**
 * 函数中嵌套函数且执行该嵌套函数返回一个固定值，直接修改为一个返回固定值的函数
 * @param {Object} ast 
 */
function untie_function_loop(ast) {
    traverse(ast, {
        FunctionDeclaration(path) {
            const node = path.node;
            if (!t.isBlockStatement(node.body)) return;
            
            const body = node.body.body;
            if (body.length === 0) return;
            
            // 收集所有不可变的绑定（变量名 -> AST节点）
            const bindings = new Map();
            
            // 第一遍：扫描所有变量声明和赋值，建立映射关系
            for (const stmt of body) {
                // 处理变量声明: const/let/var x = value
                if (t.isVariableDeclaration(stmt)) {
                    for (const decl of stmt.declarations) {
                        if (t.isIdentifier(decl.id) && decl.init) {
                            bindings.set(decl.id.name, decl.init);
                        }
                    }
                }
                // 处理赋值表达式: x = function() { return y; }
                else if (t.isExpressionStatement(stmt) && t.isAssignmentExpression(stmt.expression)) {
                    const assign = stmt.expression;
                    if (t.isIdentifier(assign.left) && assign.right) {
                        bindings.set(assign.left.name, assign.right);
                    }
                }
            }
            
            // 第二遍：查找return语句，尝试解析返回值到最终的固定值
            const lastStmt = body[body.length - 1];
            if (!t.isReturnStatement(lastStmt) || !lastStmt.argument) return;
            
            // 递归解析返回值，将所有变量引用替换为它们的实际值
            const resolvedValue = resolveToConstant(lastStmt.argument, bindings);
            
            // 如果成功解析为固定值，则简化函数
            if (resolvedValue && isConstantExpression(resolvedValue)) {
                path.replaceWith(t.functionDeclaration(
                    node.id,
                    node.params,
                    t.blockStatement([t.returnStatement(resolvedValue)])
                ));
                console.log(`简化函数 ${node.id.name}: 解析并返回固定值`);
            }
        }
    });
}

/**
 * 递归解析表达式，将变量引用替换为它们的实际值
 */
function resolveToConstant(node, bindings, visited = new Set()) {
    if (!node) return null;
    
    // 如果是标识符（变量引用），查找其绑定的值
    if (t.isIdentifier(node)) {
        // 防止循环引用
        if (visited.has(node.name)) return null;
        visited.add(node.name);
        
        const binding = bindings.get(node.name);
        if (binding) {
            // 递归解析绑定的值（可能是另一个变量）
            return resolveToConstant(binding, bindings, visited);
        }
        return null; // 未找到绑定，无法解析
    }
    
    // 如果是函数表达式，检查它是否只是简单地返回某个变量
    if (t.isFunctionExpression(node) || t.isArrowFunctionExpression(node)) {
        const funcBody = node.body;
        
        // 处理箭头函数: () => x
        if (t.isIdentifier(funcBody)) {
            return resolveToConstant(funcBody, bindings, new Set(visited));
        }
        
        // 处理普通函数: function() { return x; }
        if (t.isBlockStatement(funcBody)) {
            const statements = funcBody.body;
            if (statements.length === 1 && t.isReturnStatement(statements[0]) && statements[0].argument) {
                return resolveToConstant(statements[0].argument, bindings, new Set(visited));
            }
        }
        
        return node; // 复杂的函数表达式，保持原样
    }
    
    // 如果是调用表达式: x()
    if (t.isCallExpression(node)) {
        const callee = node.callee;
        
        // 如果调用的是一个已知绑定到函数的变量，尝试展开
        if (t.isIdentifier(callee)) {
            const binding = bindings.get(callee.name);
            if (binding && (t.isFunctionExpression(binding) || t.isArrowFunctionExpression(binding))) {
                // 递归解析函数体中的返回值
                return resolveToConstant(binding, bindings, visited);
            }
        }
        
        return node; // 其他调用表达式保持原样
    }
    
    // 对于字面量、数组、对象等固定值，直接返回（可以深拷贝以避免共享）
    if (isConstantExpression(node)) {
        return node;
    }
    
    // 其他情况，保持原样
    return node;
}

/**
 * 判断一个AST节点是否是固定值（字面量、数组、对象等）
 */
function isConstantExpression(node) {
    if (!node) return false;
    
    // 字面量：字符串、数字、布尔值、null、正则等
    if (t.isLiteral(node)) return true;
    
    // 数组表达式（递归检查元素）
    if (t.isArrayExpression(node)) {
        return node.elements.every(elem => !elem || isConstantExpression(elem));
    }
    
    // 对象表达式（递归检查属性值）
    if (t.isObjectExpression(node)) {
        return node.properties.every(prop => {
            if (t.isObjectProperty(prop)) {
                return isConstantExpression(prop.value);
            }
            return true;
        });
    }
    
    return false;
}

function main() {
  const inputFile = path.join(__dirname, "lzltool_02.js");
  const outputFile = path.join(__dirname, "去除死代码2_ob.js");

  console.log("读取源文件:", inputFile);
  let sourceCode = fs.readFileSync(inputFile, "utf-8");
  let ast = parse.parse(sourceCode);

  console.log("开始解混淆处理...");
  const result = untie_sixteen_name(ast);
  
  console.log("写入输出文件:", outputFile);
  fs.writeFileSync(outputFile, result, "utf-8");
  console.log("处理完成！");
}

main();
