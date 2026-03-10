# Sorftime MCP 工具使用指南

## 任务要求

使用 Sorftime MCP 工具获取亚马逊 ASIN **B0CC1MY968** 的产品调研数据，调研要求为 **"2"**。

需要获取的信息包括：
- 产品详细信息
- 市场分析数据
- 关键词数据
- 其他相关分析数据

## 当前状态

已创建以下文件：

1. **sorftime_research.py** - 主要的调研脚本（使用 HTTP API）
2. **sorftime_mcp_client.py** - MCP SDK 客户端（使用 MCP 协议）
3. **README_SORFTIME.md** - 详细的使用说明文档

## 配置步骤

### 方法 1: 使用 HTTP API（推荐）

1. **获取 API Key**
   - 访问 https://www.sorftime.com 注册账户
   - 获取 API Key

2. **设置环境变量**
   ```bash
   export SORFTIME_API_KEY="your_api_key_here"
   ```

3. **运行脚本**
   ```bash
   python3 sorftime_research.py
   ```

### 方法 2: 配置 MCP 服务器（Cursor IDE）

1. **打开 Cursor 设置**
   - 按 `Cmd + ,` (macOS) 或 `Ctrl + ,` (Windows)
   - 导航到 **Tools & MCP**

2. **添加 Sorftime MCP 服务器**
   - 点击 **"Add new MCP server"**
   - 填写以下信息：
     - **Name**: `sorftime`
     - **Type**: `streamableHttp`
     - **URL**: `https://mcp.sorftime.com`
     - **Headers**: 
       ```json
       {
         "Authorization": "Bearer YOUR_API_KEY"
       }
       ```
   - 点击 Install 并重启 Cursor

3. **验证配置**
   - 在 Cursor 中询问 Claude: "What MCP tools do you have available?"
   - 应该能看到 Sorftime 相关的工具

## 运行脚本

### 基本运行

```bash
cd /workspace
python3 sorftime_research.py
```

### 输出文件

运行后会生成：

1. **sorftime_research_report_B0CC1MY968_{timestamp}.txt**
   - 完整的文本格式分析报告

2. **sorftime_research_data_B0CC1MY968_{timestamp}.json**
   - 原始 JSON 数据

## 报告内容结构

报告包含以下部分：

### 1. 产品详细信息
- 产品标题
- 品牌
- 价格
- 评分和评论数量
- 类别和排名

### 2. 市场分析数据
- 销售估算
- 市场趋势
- 竞争水平
- 市场份额

### 3. 关键词数据
- 主要关键词列表
- 相关关键词列表
- 关键词搜索量数据

### 4. 竞争对手分析（如果可用）
- 主要竞争对手信息
- 竞争对比数据

### 5. 历史数据趋势（如果可用）
- 价格趋势
- 排名趋势
- 销售趋势

## 故障排除

### 问题：未找到 API Key

**错误信息：**
```
未找到 Sorftime API Key。请设置环境变量 SORFTIME_API_KEY 或 SORFTIME_MCP_KEY
```

**解决方案：**
1. 检查环境变量是否设置：
   ```bash
   echo $SORFTIME_API_KEY
   ```

2. 设置环境变量：
   ```bash
   export SORFTIME_API_KEY="your_key_here"
   ```

3. 或者在脚本中直接设置（不推荐，安全性较低）

### 问题：API 调用失败

**可能原因：**
- API Key 无效或已过期
- 网络连接问题
- API 配额已用完
- API 端点格式变更

**解决方案：**
1. 验证 API Key 有效性
2. 检查网络连接
3. 查看 Sorftime 账户的 API 使用情况
4. 参考 [Sorftime API 文档](https://www.sorftime.com/en-US/api)

### 问题：返回模拟数据

如果脚本返回模拟数据，说明：
- 无法连接到 Sorftime MCP API
- 需要配置有效的 API Key
- 检查 API 端点是否正确

## API 端点信息

根据 Sorftime 文档：

- **基础 URL**: `https://mcp.sorftime.com`
- **认证方式**: API Key（通过查询参数 `?key=YOUR_KEY` 或请求头）
- **支持的端点**:
  - `/asin/{asin}` - 获取产品数据
  - `/product/{asin}` - 产品信息
  - `/research/{asin}` - 调研数据
  - `/product-research` - 产品调研

## 调研级别说明

调研要求 "2" 可能对应：
- **级别 1**: 基础产品信息
- **级别 2**: 详细产品信息 + 市场分析 + 关键词数据（当前需求）
- **级别 3**: 完整数据 + 历史趋势 + 竞争对手分析

## 技术支持

- **Sorftime 官网**: https://www.sorftime.com
- **API 文档**: https://www.sorftime.com/en-US/api
- **MCP 服务**: https://www.sorftime.com/en-US/mcp
- **MCP 服务器页面**: https://mcp.so/server/sorftimeamazondataanalysismcp

## 下一步操作

1. **配置 API Key**
   - 获取有效的 Sorftime API Key
   - 设置环境变量

2. **运行脚本**
   ```bash
   python3 sorftime_research.py
   ```

3. **查看报告**
   - 打开生成的 TXT 报告文件
   - 查看 JSON 数据文件进行进一步分析

4. **自定义分析**
   - 根据需要修改脚本
   - 添加额外的数据分析功能

## 注意事项

1. **API 限制**: Sorftime API 有速率限制，取决于订阅计划
2. **数据访问**: 某些高级数据可能需要高级订阅
3. **服务条款**: 确保遵守 Sorftime 的服务条款和使用限制
4. **数据准确性**: API 返回的数据仅供参考，实际决策需要综合多方信息
