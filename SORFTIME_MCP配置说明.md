# Sorftime MCP 工具配置说明

## 当前状态

⚠️ **Sorftime MCP 服务器未在当前环境中配置**

要使用 Sorftime MCP 工具对亚马逊 ASIN 进行产品调研分析，需要先配置 MCP 服务器。

## 配置方法

### 方法 1: 在 Cursor IDE 中配置 MCP 服务器（推荐）

1. 打开 Cursor IDE 设置
2. 找到 MCP (Model Context Protocol) 配置部分
3. 添加 Sorftime MCP 服务器配置：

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

### 方法 2: 使用环境变量

```bash
export SORFTIME_API_KEY=your_api_key_here
```

### 方法 3: 使用配置文件

创建 `~/.sorftime/config.json` 或项目根目录下的 `sorftime_config.json`：

```json
{
  "api_key": "your_api_key_here"
}
```

## 获取 API 密钥

1. 访问 Sorftime 官网: https://www.sorftime.com/en-US/mcp
2. 注册账号并获取 API 密钥
3. 每月包含 30,000 次 API 调用

## 使用方法

配置完成后，可以直接使用 Python 脚本：

```bash
python3 sorftime_asin_research.py B0CC1MY968
```

或者通过 MCP 工具直接调用（配置完成后）。

## 功能说明

Sorftime MCP 工具提供以下功能：

- ✅ 产品详情和趋势数据
- ✅ 买家评论分析
- ✅ 反向 ASIN 关键词查找
- ✅ 关键词排名趋势跟踪
- ✅ 市场趋势分析
- ✅ 类别竞争分析
- ✅ 热门搜索关键词

## 支持的市场

- Amazon: 14 个全球市场（美国、日本、英国、德国、法国、印度、加拿大、西班牙、意大利、墨西哥、阿联酋、澳大利亚、巴西、沙特阿拉伯）
- TikTok Shop: 6 个主要站点
- 1688 供应链数据
