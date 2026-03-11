# Sorftime MCP ASIN 调研工具使用说明

## 概述

本工具使用 Sorftime MCP API 对 Amazon ASIN 进行深度调研，获取以下信息：

1. **产品详情**：标题、品牌、价格、评分、评论数、BSR排名、上架时间、库存状态、产品尺寸/重量
2. **月销量和历史趋势**：平均月销量、销量历史、价格历史、排名历史
3. **核心词排名和自然流量词**：核心关键词排名、自然流量关键词
4. **差评关键词分析**：差评数量、差评比例、差评关键词、高频词汇
5. **Q&A分析**：Q&A总数、问题主题分布、热门问题
6. **旺季时间**：销量高峰期月份分析

## 配置 API Key

Sorftime MCP API 需要认证。请设置以下环境变量之一：

```bash
export SORFTIME_API_KEY="your_api_key_here"
# 或
export SORFTIME_KEY="your_api_key_here"
# 或
export MCP_SORFTIME_KEY="your_api_key_here"
```

获取 API Key：
- 访问 [Sorftime MCP 服务页面](https://www.sorftime.com/en-US/mcp)
- 注册账号并获取 API Key
- 免费 tier：30,000 MCP 调用/月

## 使用方法

### 方法1：使用完整调研脚本

```bash
python3 sorftime_research_complete.py
```

### 方法2：使用基础脚本

```bash
python3 sorftime_research.py
```

## 输出文件

调研结果会保存到 JSON 文件：
- `sorftime_result_B0CWN2PGF8.json`

## 支持的工具

脚本会调用以下 Sorftime MCP 工具：

1. `product_detail` - 获取产品详情
2. `product_reviews` - 获取产品评论（最多100条）
3. `product_traffic_terms` - 获取流量关键词
4. `product_trend` - 获取产品趋势（销量、价格、排名）
5. `product_qa` - 获取产品 Q&A

## 数据结构

输出 JSON 文件包含以下结构：

```json
{
  "asin": "B0CWN2PGF8",
  "amz_site": "US",
  "research_date": "2026-03-11T...",
  "data": {
    "product_detail": {
      "title": "...",
      "brand": "...",
      "price": "...",
      "rating": "...",
      "review_count": "...",
      "bsr_rank": "...",
      "first_available_date": "...",
      "in_stock": "...",
      "dimensions": "...",
      "weight": "..."
    },
    "sales_trend": {
      "monthly_sales": [...],
      "average_monthly_sales": ...,
      "price_history": [...],
      "rank_history": [...],
      "peak_season": {
        "peak_months": [...]
      }
    },
    "keyword_rankings": {
      "core_keywords": [...],
      "organic_keywords": [...],
      "total_keywords": ...
    },
    "negative_review_analysis": {
      "total_reviews": ...,
      "negative_reviews_count": ...,
      "negative_reviews_percentage": ...,
      "negative_keywords": {...},
      "top_words_in_negative_reviews": {...}
    },
    "qa_analysis": {
      "total_qa": ...,
      "qa_list": [...],
      "question_topics": {...},
      "top_questions": [...]
    }
  }
}
```

## 注意事项

1. API 调用有速率限制，请合理使用
2. 免费 tier 每月有调用次数限制
3. 某些数据可能需要付费订阅才能获取
4. 响应格式为 SSE (Server-Sent Events)，脚本已处理

## 故障排除

如果遇到 "需要 API key 认证" 错误：
1. 检查环境变量是否设置正确
2. 确认 API key 是否有效
3. 检查网络连接是否正常
4. 确认 API key 是否有足够的调用次数
