# Sorftime MCP ASIN 产品调研分析 - 使用说明

## 当前状态

已创建分析脚本和报告模板，但由于无法直接访问 Sorftime MCP 工具，需要配置 MCP 服务器才能获取实时数据。

## ASIN 信息
- **目标 ASIN**: B0CC1MY968
- **调研要求**: 提示词 2

## 已创建的文件

1. **sorftime_analysis.py** - 基础分析脚本
2. **get_asin_data.py** - 完整的数据获取和分析脚本
3. **asin_B0CC1MY968_analysis_report.md** - 分析报告模板

## 配置 Sorftime MCP 服务器

要使用 Sorftime MCP 工具获取实时数据，需要：

### 1. 获取 API Key
- 访问 [Sorftime 官网](https://www.sorftime.com/en-US/mcp)
- 注册/登录 Sorftime Enterprise Solutions
- 激活 MCP 服务
- 获取 MCP 服务地址和 API Key

### 2. 配置 MCP 服务器

在 Cursor 中配置 Sorftime MCP 服务器：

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

## 使用方法

配置完成后，运行：

```bash
python3 get_asin_data.py
```

脚本将：
1. 尝试通过 MCP 工具获取 ASIN 数据
2. 如果成功，生成完整的分析报告
3. 如果失败，生成包含配置说明的报告

## 预期分析内容（提示词 2）

根据 Sorftime MCP 的功能和"提示词 2"的要求，分析报告应包含：

1. **产品基础信息分析**
2. **销售数据深度分析**
3. **评价与反馈分析**
4. **关键词策略分析**
5. **市场竞争格局分析**
6. **市场趋势预测**
7. **投资建议与风险评估**

## 注意事项

- Sorftime MCP 服务可能需要付费订阅
- 免费 tier 提供 30,000 MCP 调用/月
- API 调用有速率限制
- 支持 Amazon 14 个全球站点

## 联系支持

如有问题，请联系：
- Sorftime 官网: https://www.sorftime.com
- MCP 服务页面: https://www.sorftime.com/en-US/mcp
