# Sorftime MCP 工具使用说明

## ASIN 产品调研分析

**当前 ASIN**: B0DKT3PWQ8  
**调研要求**: 提示词 2

## 配置 Sorftime MCP 服务器

要使用 Sorftime MCP 工具获取亚马逊产品数据，需要先在 Cursor 中配置 MCP 服务器。

### 配置步骤

1. **打开 Cursor 设置**
   - 进入 Settings → Features → Model Context Protocol (MCP)

2. **添加 Sorftime MCP 服务器**
   ```json
   {
     "mcpServers": {
       "sorftimeamazondataanalysismcp": {
         "url": "https://mcp.sorftime.com",
         "apiKey": "YOUR_SORFTIME_API_KEY"
       }
     }
   }
   ```

3. **获取 API Key**
   - 访问 [Sorftime 官网](https://www.sorftime.com/en-US/mcp)
   - 注册账号并获取 API Key
   - 将 API Key 配置到 Cursor 中

4. **验证配置**
   - 配置完成后，重启 Cursor
   - 在 AI 对话中请求："请使用 Sorftime MCP 工具获取 ASIN B0DKT3PWQ8 的产品数据"

## 分析维度

根据调研要求（提示词 2），分析报告包含以下 6 个维度：

1. **产品基本信息**
   - 标题、品牌、分类
   - 上架时间、卖家信息
   - 产品图片、变体信息

2. **价格与销售数据**
   - 当前价格、历史价格趋势
   - 预估月销量、销售额估算
   - BSR 排名及趋势

3. **评论与评分**
   - 总评论数、平均评分
   - 评分分布、评论趋势
   - 评论质量分析

4. **关键词排名**
   - 主要关键词及排名
   - 搜索量、竞争度
   - 关键词趋势分析

5. **竞争对手分析**
   - 同类产品数量
   - 市场份额、竞争强度
   - 竞争对手对比分析

6. **市场趋势**
   - 需求趋势、季节性分析
   - 增长潜力、市场机会
   - 市场预测

## 使用方法

### 方法 1: 直接在 Cursor AI 中使用

在 Cursor AI 对话中直接请求：
```
请使用 Sorftime MCP 工具对 ASIN B0DKT3PWQ8 进行产品调研分析。
调研要求/提示词：2
```

### 方法 2: 使用 Python 脚本

运行分析脚本：
```bash
python3 sorftime_asin_analysis_B0DKT3PWQ8.py
```

## 输出文件

- `sorftime_analysis_B0DKT3PWQ8.json` - JSON 格式的分析报告
- `sorftime_asin_analysis_B0DKT3PWQ8.py` - Python 分析脚本

## 注意事项

1. **API 调用限制**: Sorftime MCP 服务有调用次数限制，具体取决于订阅计划
2. **数据准确性**: 数据来源于 Sorftime 平台，仅供参考
3. **配置要求**: 必须正确配置 MCP 服务器才能获取实际数据

## 相关链接

- [Sorftime MCP 文档](https://www.sorftime.com/en-US/mcp)
- [Sorftime 官网](https://www.sorftime.com)
- [产品页面](https://www.amazon.com/dp/B0DKT3PWQ8)
