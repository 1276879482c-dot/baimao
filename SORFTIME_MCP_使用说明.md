# Sorftime MCP 工具使用说明

## 概述
本指南说明如何使用 Sorftime MCP 工具对亚马逊 ASIN 进行产品调研分析。

## 当前 ASIN
**B0CC1MY968**

## 配置方法

### 方法 1: 通过 Cursor 设置界面配置
1. 打开 Cursor 设置 (Cmd/Ctrl + ,)
2. 导航到 "Tools & MCP" 部分
3. 点击 "Add new MCP server"
4. 填写以下信息：
   - **Name**: sorftime
   - **Type**: Streamable HTTP (SSE)
   - **URL**: https://mcp.sorftime.com
   - **Headers**: 
     ```json
     {
       "Authorization": "Bearer YOUR_API_KEY"
     }
     ```
5. 点击 Install 并重启 Cursor

### 方法 2: 通过 JSON 配置文件
在以下位置创建或编辑 `mcp.json` 文件：

- **Linux**: `~/.config/cursor/mcp.json`
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%APPDATA%\Cursor\mcp.json`

配置文件内容：
```json
{
  "mcpServers": {
    "sorftime": {
      "url": "https://mcp.sorftime.com",
      "headers": {
        "Authorization": "Bearer YOUR_API_KEY_HERE"
      },
      "transport": "sse"
    }
  }
}
```

## 可用的 API 方法

Sorftime MCP 提供以下工具：

1. **product_detail** - 获取产品详情
   - 参数: `{"asin": "B0CC1MY968"}`
   - 返回: 产品标题、价格、评分、排名等信息

2. **product_trend** - 获取产品趋势数据
   - 参数: `{"asin": "B0CC1MY968"}`
   - 返回: 销售趋势、价格趋势、排名趋势

3. **product_reviews** - 获取产品评论
   - 参数: `{"asin": "B0CC1MY968", "limit": 100}`
   - 返回: 用户评论列表

4. **product_traffic_terms** - 获取产品流量关键词
   - 参数: `{"asin": "B0CC1MY968"}`
   - 返回: 关键词及其流量数据

5. **competitor_product_keywords** - 竞争对手关键词定位
6. **category_report** - 类别市场分析报告

## 使用方法

### 在 Cursor 中使用
配置完成后，直接在 Cursor 聊天中请求：
```
请使用 Sorftime MCP 工具获取 ASIN B0CC1MY968 的产品详情
```

### 使用 Python 脚本
已创建 `sorftime_asin_analysis.py` 脚本，可以通过以下方式使用：

1. 设置环境变量：
   ```bash
   export SORFTIME_API_KEY="your_api_key_here"
   ```

2. 运行脚本：
   ```bash
   python3 sorftime_asin_analysis.py
   ```

3. 查看结果：
   - 分析报告: `asin_B0CC1MY968_analysis_report.txt`
   - 原始数据: `asin_B0CC1MY968_raw_data.json`

## 输出文件

脚本运行后会生成：
- `asin_B0CC1MY968_analysis_report.txt` - 格式化的分析报告
- `asin_B0CC1MY968_raw_data.json` - 原始 JSON 数据

## 注意事项

1. **API Key**: 需要有效的 Sorftime API Key 才能使用
2. **重启 Cursor**: 配置 MCP 服务器后需要完全重启 Cursor
3. **工具限制**: Cursor 最多支持 40 个工具，建议使用分类端点
4. **市场支持**: 支持 Amazon US, UK, Germany, France, Canada, Japan 等 14 个市场

## 获取 API Key

请访问 [Sorftime 官网](https://www.sorftime.com) 注册并获取 API Key。
