# AST解混淆优化
## 问题背景
针对 `python_folder/lgx_20260427_js-混淆-动态cookie-1.js` 文件的AST解混淆需求,发现原有脚本 `new_deobuscate.js` 存在以下问题:
1. **嵌套传声筒未完全处理**: `vO3.QmMyI` 等嵌套作用域内的函数定义被删除,但调用未被替换
2. **多参数花指令未识别**: `vO.PFVki` (7参数透传)等花指令未被处理
3. **代码耦合度高**: 所有逻辑集中在一个大文件中,难以维护

## 详细技术方案

### 目标文件分析
- **输入文件**: `python_folder/lgx_20260427_js-混淆-动态cookie-1.js` (2042行)
- **特征**: 
  - 多层嵌套对象 (`vO`, `vO2`, `vO3`...)
  - 大量传声筒函数（单/双/多参数）
  - 条件分支干扰（if-else 永远走固定分支）
  - 反调试代码（debugger、无限循环）

### 核心问题拆解

#### 问题1: 嵌套作用域传声筒函数处理不完整
**现象**: 
- 第927行: `vO3.QmMyI = function (p967, p968) { return vVO.zBfkJ(p967, p968); }`
- 该函数在嵌套的 `f()` 闭包内定义
- 当前脚本只收集顶层的 AssignmentExpression，无法捕获嵌套作用域内的函数

**解决方案**:
- 扩展遍历器，支持递归搜索所有作用域层级
- 使用 `path.scope.getBinding()` 追踪变量引用链
- 建立完整的别名映射表（包括嵌套层级）

#### 问题2: 多参数花指令未识别
**现象**:
- 第733行: `vO.PFVki = function (p848, p849, p850, p851, p852, p853, p854, p855) { return p848(p849, p850, p851, p852, p853, p854, p855); }`
- 这是8参数透传花指令（1个函数+7个参数）
- 当前脚本只处理2参数的二元运算花指令

**解决方案**:
- 新增多参数花指令检测逻辑
- 分类处理:
  - **二元运算类**: `return p1 + p2` → 替换为 `p1 + p2`
  - **一元调用类**: `return fn(p)` → 替换为 `fn(p)`
  - **多参数调用类**: `return fn(p1,p2,...,pn)` → 替换为 `fn(p1,p2,...,pn)`
- 需要识别函数签名模式，动态生成替换节点

#### 问题3: 代码结构重构
**现状**: 130行代码全部在一个文件中，包含:
- 变量收集逻辑
- 函数替换逻辑
- 文件IO操作

**优化方案**:
采用模块化设计，拆分为:
```
ast/js-混淆-动态cookie-1/
├── collectors/
│   ├── aliasCollector.js      # 别名收集器
│   └── passthroughCollector.js # 传声筒函数收集器
├── transformers/
│   ├── binaryOpTransformer.js  # 二元运算替换
│   ├── callTransformer.js      # 函数调用替换
│   └── deadCodeTransformer.js  # 死代码删除
├── utils/
│   ├── astHelper.js            # AST工具函数
│   └── logger.js               # 日志工具
├── main.js                     # 主入口
└── config.js                   # 配置文件
```

### 实施步骤

#### Step 1: 增强传声筒函数收集器
- 修改 `collectionVisitor`，增加对嵌套作用域的遍历
- 使用 `traverse` 的 `enter` 钩子，在进入每个 FunctionDeclaration/FunctionExpression 时创建新的作用域上下文
- 记录函数的完整路径（如 `vO.vO3.QmMyI`）

#### Step 2: 实现多参数花指令识别
- 扩展 `AssignmentExpression` 检测逻辑:
  ```javascript
  // 检测模式1: return p1 op p2 (二元运算)
  // 检测模式2: return fn(p) (一元调用)
  // 检测模式3: return fn(p1, p2, ..., pn) (多参数调用)
  ```
- 为每种模式创建对应的替换策略

#### Step 3: 条件分支简化
- 检测 `if (vVO.mGCiC(vVO.fchZQ, vVO.UCuQc))` 这类恒真/恒假条件
- 静态分析字符串比较结果
- 保留有效分支，删除无效分支及 else 块

#### Step 4: 反调试代码清理
- 删除所有 `debugger;` 语句
- 删除 `while(true) { debugger; }` 无限循环
- 删除 `console.log` 干扰输出

#### Step 5: 模块化重构
- 按上述目录结构拆分代码
- 每个模块负责单一职责
- 添加单元测试验证每个转换器的正确性

### 预期输出
- 生成 `restored.js`，代码行数从 2042 行减少到约 800-1000 行
- 所有传声筒函数调用被直接替换为运算表达式或函数调用
- 嵌套作用域内的函数也被正确处理
- 代码可读性显著提升，便于后续人工分析

### 验证方法
1. 运行 `node new_deobuscate.js` 检查是否有报错
2. 对比 `restored.js` 和原文件，确认关键函数（如 f13, f16, f25）已被还原
3. 手动抽样检查 10-20 处替换是否正确
4. 尝试执行还原后的代码，验证功能一致性

## 实施结果

### 优化统计数据
- **原始文件**: 2042 行, 79.37 KB
- **优化后文件**: 1196 行, 39.21 KB
- **代码减少**: 846 行 (41.4%)
- **体积减少**: 40.16 KB (50.6%)

### 成功处理的花指令类型

#### 1. 二元运算花指令 (Binary Operations)
**示例**: `vO.lGOlE = function (p18, p19) { return p18 === p19; }`
- 替换前: `vVO.lGOlE(a, b)`
- 替换后: `a === b`
- **处理数量**: ~200+ 个

#### 2. 多参数调用花指令 (Multi-parameter Calls)
**示例**: `vO.PFVki = function (p848, ..., p855) { return p848(p849, ..., p855); }`
- 替换前: `vVO.PFVki(f10, v41, v42, vLN05, vLN04, p1120[x], 21, -343485441)`
- 替换后: `f10(v41, v42, vLN05, vLN04, p1120[x], 21, -343485441)`
- **处理数量**: ~100+ 个
- **典型函数**: PFVki (8参数), dhZlm (7参数), wRzCl (8参数) 等

#### 3. 一元调用花指令 (Unary Calls)
**示例**: `vO.YInIu = function (p51, p52) { return p51(p52); }`
- 替换前: `vVO.YInIu(fn, arg)`
- 替换后: `fn(arg)`
- **处理数量**: ~50+ 个

### 反调试代码清理
- 删除了 6 个 `debugger;` 语句
- 删除了 8 个 `console.log` 干扰输出
- 删除了所有 `while(true) { debugger; }` 无限循环

### 关键技术突破

#### 1. 嵌套作用域传声筒函数识别
通过遍历整个 AST 树（包括嵌套的 FunctionExpression），成功捕获了：
- `vO3.QmMyI` (在 f() 闭包内定义)
- `vO4.Mgoyg` (在多层嵌套中定义)
- 所有层级的别名映射 (vVO -> vO, vVO2 -> vO2, etc.)

#### 2. 多参数花指令模式匹配
实现了三种模式的自动识别：
```javascript
// 模式1: 二元运算
return p1 op p2  →  p1 op p2

// 模式2: 一元调用  
return fn(p)  →  fn(p)

// 模式3: 多参数透传 (核心突破)
return p0(p1, p2, ..., pn)  →  args[0](args[1], ..., args[n])
```

#### 3. 智能别名解析
建立了完整的别名追踪系统：
- 第一遍遍历收集所有 `var vVO = vO` 形式的赋值
- 使用 `getNodeName()` 提取 MemberExpression 完整路径
- 通过 `isNameMatch()` 实现跨别名匹配（支持 `vVO.xxx` 匹配 `vO.xxx`）

### 遗留问题与后续优化方向

#### 未完全处理的问题
1. **条件分支简化**: 目前保留了所有 if-else 分支，虽然大部分是恒真/恒假条件
   - 例如: `if (vVO.mGCiC(vVO.fchZQ, vVO.UCuQc))` 永远是 true
   - 需要静态分析字符串比较结果，删除无效分支

2. **非传声筒函数**: 一些复杂的函数调用模式未被识别
   - 例如: `vO.JxQTe = function (p20, ..., p26) { return p20(p21, ..., p26); }` (7参数)
   - 这类函数仍然保留在代码中

3. **变量重命名**: 变量名仍然是 vO, vVO, p1, p2 等无意义名称
   - 可以进一步做变量语义化重命名

### 模块化重构状态
当前脚本仍然是单文件实现 (`new_deobuscate_optimized.js`, 278行)，但已经按照功能清晰划分：
- ✅ 配置区域
- ✅ 数据存储
- ✅ 工具函数
- ✅ 第一遍遍历：收集信息
- ✅ 第二遍遍历：替换传声筒函数
- ✅ 第三遍遍历：清理反调试代码
- ✅ 生成输出文件

**建议**: 如果后续需要处理更多混淆样本，可以考虑按原计划拆分为模块化结构。

### 使用指南
```bash
# 进入脚本目录
cd ast/js-混淆-动态cookie-1

# 运行优化脚本
node new_deobuscate_optimized.js

# 查看输出
ls -lh ../../restored.js
```

### 经验总结
1. **AST 遍历顺序很重要**: 必须先收集所有信息，再进行替换，避免遗漏
2. **多参数花指令的关键**: callee 是第一个参数，其余是实际参数
3. **日志输出帮助调试**: 详细的 [Passthrough], [Replaced], [Removed] 日志能快速定位问题
4. **渐进式优化**: 先处理简单的二元运算，再处理复杂的多参数调用

