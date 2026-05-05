## 技术规格与执行计划

### 目标文件分析：
- 源文件：`ast/ast_practice/lzltool_01_deob.js`
- 有效代码：第84-85行 `let lgx = 1; console.log(lgx);`
- 死代码特征：
  1. 自执行函数（IIFE）包含无限循环逻辑（21-43行）
  2. 闭包构造器函数（45-60行）
  3. 字符串混淆函数调用（62-72行）
  4. 辅助函数定义（1-19行, 74-82行）

### 技术方案：
使用 Babel AST 工具链进行静态分析和代码清理：
1. **AST解析**：使用 @babel/parser 解析源代码为抽象语法树
2. **死代码检测规则**（可扩展框架）：
   - 规则1：移除未使用的函数声明（通过引用分析）
   - 规则2：移除无副作用的自执行函数（IIFE）
   - 规则3：移除仅用于混淆的变量赋值和闭包结构
   - 规则4：保留有实际输出的语句（console.log等）
3. **AST转换**：使用 @babel/traverse 遍历并标记/移除节点
4. **代码生成**：使用 @babel/generator 输出清理后的代码

### 执行步骤：
1. 创建死代码去除脚本 `ast/ast_practice/remove_dead_code.js`
2. 实现可扩展的规则引擎架构：
   ```javascript
   const deadCodeRules = [
     removeUnusedFunctions,
     removeSideEffectFreeIIFE,
     removeObfuscationHelpers,
     // 可轻松添加新规则...
   ];
   ```
3. 运行脚本处理目标文件，输出到 `ast/ast_practice/去除死代码.js`
4. 验证输出结果是否仅包含两行有效代码

## 迭代过程记录

[Loop 1] 遇到的问题: 初次运行时在嵌套 traverse 调用中出现作用域错误 -> 解决方案: 改用递归函数直接遍历 AST 节点，避免嵌套 traverse 的作用域问题

[Loop 2] 遇到的问题: 部分混淆函数（var_0, var_5）未被移除，因为它们相互引用 -> 解决方案: 增强规则1，采用基于命名模式的策略，直接移除所有 var_\d+ 模式的函数声明；新增规则5专门处理混淆变量的引用和调用

[Loop 3 - 修正] 发现的问题: 原实现通过硬编码 `['lgx']` 指定保留变量，不符合自动化原则 -> 解决方案: 重构为基于命名模式的自动识别策略，移除所有 `var_\d+` 模式的混淆代码，保留非混淆模式的有效代码。同时修复 traverse 中移除节点后访问 path.node 导致的 null 错误

## 最终结果

✅ **任务完成**
- 输入文件：86行混淆代码
- 输出文件：2行有效代码
- 执行的规则轮次：2轮
- 应用的规则：4个（移除无限循环IIFE、移除混淆函数、移除混淆变量、移除混淆调用和空语句）
- 输出验证：代码可正常执行，输出结果为 `1`

### 核心改进：
- ❌ **旧实现问题**：通过硬编码 `['lgx']` 指定保留变量，不符合自动化原则
- ✅ **新实现优势**：基于命名模式自动识别混淆代码（`var_\d+`），无需预设白名单
- 🎯 **设计哲学**：识别并移除混淆特征，而非标记要保留的代码

## 经验积累

### 核心设计理念转变：

**错误做法**：通过硬编码白名单指定要保留的变量（如 `['lgx']`）
**正确做法**：基于命名模式和代码特征自动识别混淆代码，保留所有非混淆的有效代码

### 可扩展的死代码检测框架设计要点：

1. **规则独立性**：每个规则是纯函数，接收 AST 和状态对象，返回布尔值表示是否有修改
2. **迭代应用**：循环应用所有规则直到没有更多修改，确保依赖关系被正确处理
3. **命名模式识别**：对于混淆代码，利用命名约定（如 var_\d+）可以快速识别和移除
4. **多层检测策略**：
   - 第一层：移除明显的死代码（无限循环 IIFE）
   - 第二层：移除混淆定义（函数声明、变量声明）
   - 第三层：清理残留引用（函数调用、空语句）
5. **两遍扫描模式**：先收集要处理的节点，再执行移除操作，避免在 traverse 中修改 AST 导致的 null 引用错误

### 添加新规则的模板：

**场景示例**：假设发现新的混淆模式 - 所有以 `_0x` 开头的十六进制变量名

```javascript
// 步骤1: 更新辅助函数（如果需要）
function isObfuscationIdentifier(name) {
  return /^var_\d+$/.test(name) || /^_0x[a-fA-F0-9]+$/.test(name);
}

// 步骤2: 创建新规则函数
function removeHexVariables(ast, state) {
  let modified = false;
  const varsToRemove = [];

  // 第一遍：收集
  traverse(ast, {
    VariableDeclarator(path) {
      if (t.isIdentifier(path.node.id) && /^_0x[a-fA-F0-9]+$/.test(path.node.id.name)) {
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
          if (t.isIdentifier(decl.id) && /^_0x[a-fA-F0-9]+$/.test(decl.id.name)) {
            console.log(`[新规则] 移除十六进制变量: ${decl.id.name}`);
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

// 步骤3: 在 rules 数组中注册
const rules = [
  { name: '移除无限循环 IIFE', fn: removeInfiniteLoopIIFE },
  { name: '移除混淆函数', fn: removeObfuscationFunctions },
  { name: '移除混淆变量', fn: removeObfuscationVariables },
  { name: '移除混淆调用和空语句', fn: removeObfuscationCalls },
  { name: '移除十六进制变量', fn: removeHexVariables },  // <-- 新增
];
```

### Babel AST 操作注意事项：
- 避免在 traverse 回调中嵌套调用 traverse，会导致作用域错误
- 移除节点后不要访问 path.node，应先保存需要的信息
- 使用 t.is* 类型检查函数确保节点类型正确