# Sorftime MCP 配置说明

## 当前状态
Sorftime MCP 服务器尚未配置。要使用 Sorftime MCP 工具进行 ASIN 产品调研，需要先完成配置。

## 配置步骤

### 1. 获取 Sorftime API Key
- 访问 https://www.sorftime.com/en-US/mcp
- 注册账号并获取 API Key

### 2. 配置 MCP 服务器
在 Cursor 的设置中配置 Sorftime MCP 服务器：

**配置文件位置**: `~/.cursor/mcp.json` 或 Cursor 设置界面

**配置示例**:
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

### 3. 使用方式
配置完成后，可以通过以下方式调用：
- 使用 `list_mcp_resources` 列出可用资源
- 使用 `fetch_mcp_resource` 获取 ASIN 数据

## 当前任务
- ASIN: B0CC1MY968
- 调研要求/提示词: 2

## 替代方案
如果无法配置 MCP，可以使用 Python 脚本直接调用 Sorftime API（需要 API Key）。
