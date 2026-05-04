---
trigger: always_on
---
# 全局规则 - JavaScript逆向工程项目规范

## 1. 任务执行前准备
- 每次执行任务前必须查看 `.lingma/memory` 目录查找相关记忆和上下文信息
- 每次执行任务前必须查看 `.lingma/skills/` 目录了解可用的技能列表及其功能
- 优先使用标准技能工具（如 `create-skill`）来创建新技能，确保规范化流程

## 2. 项目目录结构与职责划分
### 核心目录说明：
- **js_folder/**: 存放JavaScript加解密逻辑代码文件
  - 文件命名格式：`lgx_YYYYMMDD_描述.js`
  - 代码要求：符合ES6+标准，使用 `module.exports` 导出函数
  - 支持同步/异步函数及WASM模块加载
  
- **nodejs_server/**: 存放Node.js HTTP服务代码
  - 主要文件：`nodejs_server.js` (Express服务器)
  - 路由配置：为每个JS模块添加对应的POST路由端点
  - 采用动态模块加载机制，支持热更新
  
- **python_folder/**: 存放Python调用脚本用于验证加解密功能
  - 文件命名格式：`lgx_YYYYMMDD_描述.py`
  - 代码要求：符合Python3标准，包含完整的类型注释和文档字符串
  - 使用loguru进行日志记录，具备完善的异常处理机制

## 3. 代码规范要求
### JavaScript代码规范：
- 遵循ES6+语法标准
- 使用模块化导出 (`module.exports`)
- 函数接收单一参数（复杂数据使用对象传递）
- 添加必要的中文注释说明关键逻辑
- 移除测试代码和不必要的console.log（调试除外）

### Python代码规范：
- 遵循Python3语法标准
- 所有函数和方法必须包含类型注释
- 每个函数需有详细的docstring说明
- 使用loguru进行统一的日志管理
- 实现完善的异常处理机制
- 网络请求必须包含超时设置和错误处理

## 4. 技能使用规范
- 创建新技能时必须使用全局 `create-skill` 工具确保标准化格式
- 技能文件必须采用目录结构：`.lingma/skills/<skill-name>/SKILL.md`
- SKILL.md文件必须包含YAML frontmatter（name和description字段）
- 根据任务需求自动选择合适的技能进行调用
- 项目级技能应遵循与全局技能相同的创建规范
 