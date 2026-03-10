# Sorftime 亚马逊产品调研分析报告

## 基本信息

- **ASIN**: B0CC1MY968
- **调研要求/提示词**: 2
- **生成时间**: 2026-03-10 02:35:01
- **分析工具**: Sorftime MCP

---

## ⚠️ 当前状态

**Sorftime MCP 服务器未配置或 API Key 未设置**

### 已完成的准备工作

1. ✅ 创建了 Sorftime MCP 产品调研脚本 (`sorftime_asin_research.py`)
2. ✅ 脚本支持调用以下 Sorftime MCP 工具：
   - 产品详情 (product_details)
   - 产品趋势 (product_trends)
   - 买家评论 (product_reviews)
   - 产品关键词反查 (product_keywords)
   - 产品排名趋势 (product_ranking)
   - 市场分析 (market_analysis)
3. ✅ 已生成报告框架和数据结构

### 需要完成的配置

要获取真实的产品数据，需要完成以下配置：

#### 方法一：配置 Sorftime MCP 服务器（推荐）

1. **获取 Sorftime API Key**
   - 访问 [Sorftime 官网 MCP 服务页面](https://www.sorftime.com/en-US/mcp)
   - 注册账户并获取 API Key

2. **在 Cursor 中配置 MCP 服务器**
   - 打开 Cursor 设置
   - 找到 MCP 服务器配置
   - 添加 Sorftime MCP 服务器配置：
     ```json
     {
       "mcpServers": {
         "sorftime": {
           "url": "https://mcp.sorftime.com",
           "apiKey": "YOUR_API_KEY_HERE"
         }
       }
     }
     ```

3. **配置完成后，可以通过以下方式使用**：
   - 使用 `list_mcp_resources` 列出可用资源
   - 使用 `fetch_mcp_resource` 获取 ASIN 数据
   - 或运行 `python3 sorftime_asin_research.py`

#### 方法二：使用环境变量（备用方案）

如果无法配置 MCP 服务器，可以设置环境变量：

```bash
export SORFTIME_API_KEY="your_api_key_here"
# 或
export SORFTIME_MCP_KEY="your_api_key_here"
```

然后运行脚本：
```bash
python3 sorftime_asin_research.py
```

---

## 调研工具功能说明

### 已实现的 MCP 工具调用

脚本 `sorftime_asin_research.py` 实现了以下 Sorftime MCP 工具的调用：

1. **产品详情 (product_details)**
   - 获取产品基本信息：标题、品牌、价格、评分、评论数等
   - 参数: `{"asin": "B0CC1MY968"}`

2. **产品趋势 (product_trends)**
   - 分析产品销售趋势、排名变化趋势
   - 参数: `{"asin": "B0CC1MY968"}`

3. **买家评论 (product_reviews)**
   - 获取买家评论数据，分析用户反馈
   - 参数: `{"asin": "B0CC1MY968", "limit": 10}`

4. **产品关键词反查 (product_keywords)**
   - 查找产品的主要关键词和相关关键词
   - 参数: `{"asin": "B0CC1MY968"}`

5. **产品排名趋势 (product_ranking)**
   - 分析产品在各类目中的排名变化
   - 参数: `{"asin": "B0CC1MY968"}`

6. **市场分析 (market_analysis)**
   - 获取市场竞争分析、市场份额等数据
   - 参数: `{"asin": "B0CC1MY968"}`

---

## 预期输出数据

配置完成后，脚本将生成包含以下信息的完整报告：

### 一、产品详细信息
- 产品标题
- 品牌信息
- 当前价格
- 平均评分
- 评论数量
- BSR 排名
- 产品类别

### 二、产品趋势分析
- 销售趋势数据
- 排名变化趋势
- 价格变化趋势

### 三、关键词数据
- 主要关键词列表
- 关键词搜索量
- 关键词排名位置

### 四、市场分析
- 市场竞争水平
- 市场份额数据
- 竞争对手信息

---

## 生成的文件

运行脚本后会生成以下文件：

1. **sorftime_report_B0CC1MY968_{timestamp}.txt**
   - 格式化的文本分析报告

2. **sorftime_data_B0CC1MY968_{timestamp}.json**
   - 原始 JSON 数据，便于程序处理

---

## 下一步操作

1. **配置 Sorftime MCP 服务器或设置 API Key**
2. **运行调研脚本**：
   ```bash
   python3 sorftime_asin_research.py
   ```
3. **查看生成的分析报告**

---

## 技术支持

- Sorftime 官网：https://www.sorftime.com
- MCP 服务页面：https://www.sorftime.com/en-US/mcp
- API 文档：https://www.sorftime.com/en-US/api

---

## 注意事项

1. API 调用有速率限制，具体取决于您的订阅计划
2. 某些数据可能需要高级订阅才能访问
3. 确保遵守 Sorftime 的服务条款和使用限制
4. 调研级别 "2" 表示中等深度的调研分析

---

*报告生成时间: 2026-03-10 02:35:01*
