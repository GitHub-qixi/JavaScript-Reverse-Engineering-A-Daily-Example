# JS逆向工程自动化流程 Skill

## 技能名称
js-reverse-auto-setup

## 技能描述
自动处理 JavaScript 逆向工程项目中的标准工作流程。当用户提供JS代码或要求规范化JS逆向代码时，自动执行：理解代码 → 创建JS文件 → 配置Node路由 → 创建Python调用脚本。

**核心能力：**
- 分析JavaScript加密/解密逻辑
- 按照项目规范拆分代码（JS + Node服务 + Python）
- 自动化生成符合 `lgx_YYYYMMDD_描述` 命名规范的文件
- 配置Express路由实现HTTP服务调用

## 触发关键词和场景

### 明确触发（用户直接要求）
- "规范化这个JS文件"
- "按照项目规范拆分代码"
- "创建新的逆向案例"
- "使用 js-reverse-auto-setup skill"
- "把这个JS转化成标准格式"

### 隐式触发（AI应主动识别）
- 用户在 `python_folder` 中创建了 `.js` 文件
- 用户提供了一段包含加密逻辑的JavaScript代码
- 用户说"帮我处理这个加密JS"
- 用户提到"分成python和js以及通过路由调用"
- 用户上传的JS文件包含完整的请求逻辑（fetch/axios等）
- 文件名包含日期格式如 `lgx_20260425_xxx.js`

### 判断规则
**当满足以下任一条件时，必须调用此 skill：**
1. 用户提供了需要拆分的JS代码文件
2. 用户明确要求"规范化"、"标准化"、"按项目规范处理"
3. 任务涉及：JS代码 → JS文件 + Node路由 + Python脚本 的转换
4. 项目是 JavaScript-Reverse-Engineering-A-Daily-Example 且需要添加新案例

## 执行步骤

### 第一步：理解和分析代码
1. 仔细阅读用户提供的JavaScript代码
2. 识别以下关键信息：
   - 加密/解密算法类型（RSA、AES、MD5、SHA等）
   - 输入参数和输出结果
   - 是否需要异步执行
   - 依赖的外部模块（crypto、wasm等）
   - 核心函数名称和功能

### 第二步：创建JS文件
在 `js_folder` 目录中创建JS文件：

**文件命名规范：**
- 格式：`lgx_YYYYMMDD_描述.js`
- 示例：`lgx_20260427_示例网站.js`

**JS文件结构模板：**

```javascript
// 如果是同步函数
module.exports = function functionName(params) {
    // 导入必要的模块
    const crypto = require('crypto');
    
    // 实现加密/解密逻辑
    // ...
    
    // 返回结果
    return result;
}

// 如果是异步函数
module.exports = async function functionName(params) {
    // 导入必要的模块
    const crypto = require('crypto');
    
    // 实现加密/解密逻辑
    // ...
    
    // 返回结果
    return result;
}

// 如果需要WASM
const fs = require("fs");
const path = require("path");

function loadWasm() {
    const wasmPath = path.join(__dirname, "wasm", "your_wasm_file.wasm");
    const buffer = fs.readFileSync(wasmPath);
    return buffer.buffer.slice(buffer.byteOffset, buffer.byteOffset + buffer.byteLength);
}

module.exports = async function functionName(params) {
    // WASM初始化和调用逻辑
    // ...
    return result;
}
```

**注意事项：**
- 必须使用 `module.exports` 导出函数
- 函数接收一个参数（可以是对象或基本类型）
- 移除所有测试代码和console.log（除非用于调试）
- 确保代码可以在Node.js环境中独立运行

### 第三步：更新Node.js服务器
在 `nodejs_server/nodejs_server.js` 中添加新的路由：

**路由添加位置：**
在现有的路由后面添加新路由，保持代码整洁

**路由模板（同步方式）：**
```javascript
app.post('/route_name', (req, res) => {
    try {
        // 按需加载模块
        const handler = loadModule('../js_folder/lgx_YYYYMMDD_描述');

        // 获取POST请求体参数
        const params = req.body;
        console.log(params)
        
        // 执行逆向逻辑
        const result = handler(params);
        console.log(result)
        
        // 返回结果
        res.send(result);
    } catch (error) {
        res.status(500).json({error: error.message});
    }
});
```

**路由模板（异步方式）：**
```javascript
app.post('/route_name', async (req, res) => {
    try {
        // 按需加载模块
        const handler = loadModule('../js_folder/lgx_YYYYMMDD_描述');

        // 获取POST请求体参数
        const params = req.body;
        console.log(params)
        
        // 执行逆向逻辑
        const result = await handler(params);
        console.log(result)
        
        // 返回结果
        res.send(result);
    } catch (error) {
        res.status(500).json({error: error.message});
    }
});
```

**路由命名规则：**
- 使用简短、有意义的名称
- 避免特殊字符，使用字母、数字和下划线
- 示例：`/zf`、`/231`、`/500d`、`/hnjtgc`

### 第四步：创建Python文件
在 `python_folder` 目录中创建Python文件：

**文件命名规范：**
- 格式：`lgx_YYYYMMDD_描述.py`
- 与JS文件名对应
- 示例：`lgx_20260427_示例网站.py`

**Python文件结构模板：**

```python
# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_YYYYMMDD_描述.py
@Author  ：lgx
@Date    ：YYYY/MM/DD HH:MM 
@Desc    ：简要描述功能
"""
import json
import requests
from loguru import logger


def call_js_service(params):
    """
    调用Node.js服务获取加密结果
    :param params: 参数字典
    :return: 加密结果
    """
    try:
        # 调用本地Node.js服务
        response = requests.post(
            url="http://localhost:3000/route_name",
            data=params
        )
        result = response.text
        logger.info(f"成功获取加密结果: {result}")
        return result
    except Exception as e:
        logger.error(f"调用JS服务失败: {e}")
        return None


def main():
    """主函数"""
    # 准备参数
    params = {
        # 根据实际需求填写参数
    }
    
    # 调用JS服务
    result = call_js_service(params)
    
    if result:
        logger.info(f"最终结果: {result}")
    else:
        logger.error("获取结果失败")


if __name__ == '__main__':
    main()
```

**高级模板（包含完整爬虫逻辑）：**

```python
# -*- coding: UTF-8 -*-
"""
@Project ：JavaScript-Reverse-Engineering-A-Daily-Example 
@File    ：lgx_YYYYMMDD_描述.py
@Author  ：lgx
@Date    ：YYYY/MM/DD HH:MM 
@Desc    ：简要描述功能
"""
import json
import requests
from loguru import logger
import asyncio


class ExampleSpider:
    def __init__(self):
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
        }
    
    def get_encrypted_data(self, params):
        """
        调用Node.js服务获取加密数据
        :param params: 参数字典
        :return: 加密结果
        """
        try:
            response = requests.post(
                url="http://localhost:3000/route_name",
                data=params
            )
            result = json.loads(response.text)
            logger.info(f"加密结果: {result}")
            return result
        except Exception as e:
            logger.error(f"调用JS服务失败: {e}")
            return None
    
    def fetch_data(self):
        """抓取数据的主逻辑"""
        # 1. 获取挑战数据或其他必要参数
        # 2. 调用加密服务
        # 3. 使用加密结果发起请求
        # 4. 解析响应
        
        pass
    
    def run(self):
        """运行爬虫"""
        try:
            self.fetch_data()
        finally:
            self.session.close()


if __name__ == '__main__':
    spider = ExampleSpider()
    spider.run()
```

### 第五步：验证和测试
1. 检查JS文件是否可以正常加载
2. 检查Node.js服务是否可以正常启动
3. 检查Python代码是否可以成功调用服务
4. 提供测试建议给用户

## 输出格式

完成所有步骤后，向用户汇报：

```
✅ 已完成JS逆向工程自动化流程配置

📁 创建的文件：
1. js_folder/lgx_YYYYMMDD_描述.js - JS加密脚本
2. python_folder/lgx_YYYYMMDD_描述.py - Python调用脚本

🔧 更新的配置：
- nodejs_server/nodejs_server.js - 添加了 /route_name 路由

📝 使用说明：
1. 启动Node.js服务：cd nodejs_server && node nodejs_server.js
2. 运行Python脚本：cd python_folder && python lgx_YYYYMMDD_描述.py

⚠️ 注意事项：
- 确保Node.js服务在3000端口运行
- 检查JS文件的导出函数是否正确
- 根据实际需求调整参数传递方式
```

## 最佳实践

### JS代码规范
1. **模块化**：始终使用 `module.exports` 导出
2. **参数处理**：函数接收单一参数，复杂数据使用对象传递
3. **错误处理**：添加try-catch处理异常
4. **依赖管理**：在文件顶部声明所有依赖
5. **注释清晰**：为关键逻辑添加中文注释

### Python代码规范
1. **日志记录**：使用loguru进行日志记录
2. **异常处理**：所有网络请求都要有异常处理
3. **资源管理**：正确关闭session和连接
4. **代码复用**：将加密调用封装为独立函数
5. **文档字符串**：为每个函数添加docstring

### Node.js服务规范
1. **按需加载**：使用loadModule函数动态加载模块
2. **缓存清除**：每次加载前清除require缓存
3. **统一错误处理**：所有路由使用相同的错误处理模式
4. **日志输出**：保留console.log用于调试
5. **路由注释**：为每个路由添加注释说明

## 常见场景处理

### 场景1：同步加密函数
直接使用同步路由模板，JS文件导出普通函数

### 场景2：异步加密函数
使用异步路由模板，JS文件导出async函数，Python中使用await

### 场景3：WASM加密
- JS文件中正确处理WASM加载和初始化
- 注意WASM文件放在 `js_folder/wasm/` 目录
- 可能需要延迟执行以确保WASM加载完成

### 场景4：多参数传递
- Python中将多个参数组织成字典
- JS函数接收字典对象并解构使用
- 保持参数名称一致

### 场景5：返回JSON数据
- JS中使用 `JSON.stringify()` 序列化结果
- Python中使用 `json.loads()` 解析结果
- 确保数据格式正确

## 故障排查

### 问题1：Node.js服务启动失败
- 检查端口3000是否被占用
- 检查express是否安装：`npm install express`
- 查看错误日志定位问题

### 问题2：Python调用失败
- 确认Node.js服务正在运行
- 检查路由名称是否正确
- 检查参数格式是否匹配

### 问题3：JS模块加载失败
- 检查文件路径是否正确
- 检查module.exports是否正确
- 检查是否有语法错误

### 问题4：加密结果不正确
- 对比浏览器中的加密过程
- 检查参数传递是否完整
- 添加console.log调试中间结果

## 示例演示

假设用户提供了一个简单的MD5加密JS代码：

**用户输入：**
```javascript
const crypto = require('crypto');
function md5Encrypt(text) {
    return crypto.createHash('md5').update(text).digest('hex');
}
```

**Skill执行结果：**

1. 创建 `js_folder/lgx_20260427_md5加密.js`
2. 在 `nodejs_server.js` 添加 `/md5` 路由
3. 创建 `python_folder/lgx_20260427_md5加密.py`
4. 提供完整的使用说明

## 注意事项

1. **不要覆盖已有文件**：如果文件已存在，提示用户并询问是否覆盖
2. **保持代码简洁**：移除不必要的测试代码和注释
3. **遵循命名规范**：严格按照日期+描述的格式命名
4. **测试完整性**：确保三个组件（JS、Node服务、Python）能协同工作
5. **文档化**：为用户清晰说明如何使用新创建的代码
