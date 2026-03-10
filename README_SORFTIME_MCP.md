# Sorftime MCP ASIN 产品调研分析 - 使用说明

## 当前状态

已创建分析脚本和报告模板，但由于无法直接访问 Sorftime MCP 工具，需要配置 MCP 服务器才能获取实时数据。

## ASIN 信息
- **目标 ASIN**: B0CWN2PGF8
- **调研要求**: 提示词 2

## 已创建的文件

1. **sorftime_mcp_client.py** - 完整的 MCP 客户端和分析脚本
2. **get_asin_data.py** - 基础数据获取脚本
3. **asin_B0CWN2PGF8_analysis_report.md** - 分析报告（当前为模板）

## 配置 Sorftime MCP 服务器

要使用 Sorftime MCP 工具获取实时数据，需要：

### 1. 获取 API Key
- 访问 [Sorftime 官网](https://www.sorftime.com/en-US/mcp)
- 注册/登录 Sorftime Enterprise Solutions
- 激活 MCP 服务
- 获取 MCP 服务地址和 API Key

### 2. 配置 MCP 服务器

在 Cursor 中配置 Sorftime MCP 服务器：

**方法 1: 通过 Cursor 设置**
1. 打开 Cursor 设置
2. 找到 MCP 服务器配置
3. 添加 Sorftime MCP 服务器配置

**方法 2: 通过配置文件**
在项目根目录或用户目录创建 `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "sorftime": {
      "type": "streamableHttp",
      "url": "https://mcp.sorftime.com?key=${YOUR_API_KEY}"
    }
  }
}
```

### 3. 设置环境变量（可选）

```bash
export SORFTIME_API_KEY="your_api_key_here"
# 或
export SORFTIME_MCP_KEY="your_api_key_here"
```

## 使用方法

### 方式 1: 使用 MCP 工具（推荐）

配置完成后，Sorftime MCP 工具应该自动可用。可以通过以下方式调用：

```python
# 在 Python 脚本中或通过 MCP 协议直接调用
# 获取产品数据
get_product_data(asin="B0CWN2PGF8", marketplace="US")

# 获取产品评价
get_product_reviews(asin="B0CWN2PGF8")

# 获取关键词数据
get_product_keywords(asin="B0CWN2PGF8")

# 获取市场趋势
get_market_trends(asin="B0CWN2PGF8")
```

### 方式 2: 使用 Python 脚本

配置 API Key 后，运行：

```bash
python3 sorftime_mcp_client.py
```

脚本将：
1. 尝试通过 MCP 工具获取 ASIN 数据
2. 如果成功，生成完整的分析报告
3. 如果失败，生成包含配置说明的报告

## 可用的 Sorftime MCP 工具

根据 Sorftime MCP 的功能，应该提供以下工具：

1. **get_product_data** - 获取产品基础数据
   - 产品标题、描述、品牌
   - 价格、销量、排名
   - 评价数据

2. **get_product_reviews** - 获取产品评价
   - 评论内容
   - 星级评分
   - Q&A 数据

3. **get_product_keywords** - 获取关键词数据
   - 相关关键词
   - 关键词排名
   - 搜索量和 CPC

4. **get_market_trends** - 获取市场趋势
   - 历史数据
   - 趋势分析
   - 竞争格局

## 预期分析内容（提示词 2）

根据 Sorftime MCP 的功能和"提示词 2"的要求，分析报告应包含：

### 1. 产品基础信息分析
- 产品标题和描述
- 品牌信息
- 产品类别和分类

### 2. 销售数据深度分析
- 价格和价格趋势
- 销量数据和预估
- Best Seller Rank (BSR)
- 收入预估

### 3. 评价与反馈分析
- 星级评分分布
- 评论数量和趋势
- 评论内容分析
- Q&A 数据分析

### 4. 关键词策略分析
- 相关关键词识别
- 关键词排名情况
- 搜索量和 CPC 数据
- 关键词趋势

### 5. 市场竞争格局分析
- 竞品对比分析
- 市场份额评估
- 价格竞争力分析
- 差异化优势识别

### 6. 市场趋势预测
- 历史数据对比
- 增长趋势分析
- 季节性趋势识别
- 未来市场预测

### 7. 投资建议与风险评估
- 市场机会评估
- 潜在风险识别
- 投资建议策略
- ROI 预估

## 注意事项

- Sorftime MCP 服务可能需要付费订阅
- 免费 tier 提供 30,000 MCP 调用/月
- API 调用有速率限制
- 支持 Amazon 14 个全球站点（US, UK, Japan, Germany, France, India, Canada, Spain, Italy, Mexico, UAE, Australia, Brazil, Saudi Arabia）

## 联系支持

如有问题，请联系：
- Sorftime 官网: https://www.sorftime.com
- MCP 服务页面: https://www.sorftime.com/en-US/mcp
