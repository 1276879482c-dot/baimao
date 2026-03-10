# Sorftime MCP 工具使用说明

## 当前状态

⚠️ **Sorftime MCP 服务器未在当前环境中配置**

## 配置步骤

### 1. 注册并激活 Sorftime MCP 服务

访问 [Sorftime MCP 服务页面](https://www.sorftime.com/en-US/mcp) 注册账号并激活 MCP 服务。

### 2. 获取认证密钥

登录后获取您的 `AUTH_KEY`。

### 3. 配置 MCP 服务器

将 `sorftime_mcp_config.json` 中的 `${AUTH_KEY}` 替换为您的实际密钥，然后在您的 AI 工具（如 Cursor、Cherry Studio 等）中配置此 JSON。

### 4. 可用的 MCP 工具

配置完成后，可以使用以下工具对 ASIN 进行分析：

- `get_product_info(asin)` - 获取产品基本信息
- `get_sales_data(asin)` - 获取销售数据
- `get_keywords(asin)` - 获取关键词分析
- `get_competition_analysis(asin)` - 获取竞争分析
- `get_historical_trends(asin)` - 获取历史趋势
- `get_review_analysis(asin)` - 获取评论分析

## 当前任务

**ASIN**: B0CC1MY968  
**调研要求**: 提示词 2

配置完成后，AI 助手将能够自动调用这些工具进行产品调研分析。

## 支持的市场

Sorftime 支持以下 14 个亚马逊站点：
- 美国 (US)
- 英国 (UK)
- 德国 (Germany)
- 法国 (France)
- 日本 (Japan)
- 印度 (India)
- 加拿大 (Canada)
- 西班牙 (Spain)
- 意大利 (Italy)
- 墨西哥 (Mexico)
- 阿联酋 (UAE)
- 澳大利亚 (Australia)
- 巴西 (Brazil)
- 沙特阿拉伯 (Saudi Arabia)

## API 限制

根据您的订阅计划，每月可能有 API 调用限制（例如 MCP 服务提供 30,000 次/月）。
