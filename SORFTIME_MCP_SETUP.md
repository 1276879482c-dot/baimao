# Sorftime MCP 服务器配置说明

## 当前状态
Sorftime MCP 服务器尚未配置，需要先完成配置才能使用。

## 配置步骤

### 方法一：通过 Cursor 设置界面配置

1. 打开 Cursor 设置 (Cmd+, 或 Ctrl+,)
2. 导航到 **Tools & MCP**
3. 点击 **"Add new MCP server"**
4. 填写以下信息：
   - **Name**: `sorftime` 或 `SorftimeAmazonDataAnalysisMCP`
   - **Type**: `streamableHttp`
   - **URL**: `https://mcp.sorftime.com`
   - **Headers**: 
     ```json
     {
       "Authorization": "Bearer YOUR_API_KEY"
     }
     ```
   或者使用查询参数方式：
   - **URL**: `https://mcp.sorftime.com?key=YOUR_API_KEY`
5. 点击 Install 并重启 Cursor

### 方法二：通过 JSON 配置文件

在项目根目录创建 `.cursor/mcp.json` 文件：

```json
{
  "mcpServers": {
    "sorftime": {
      "url": "https://mcp.sorftime.com",
      "headers": {
        "Authorization": "Bearer YOUR_API_KEY"
      }
    }
  }
}
```

或者使用查询参数方式：

```json
{
  "mcpServers": {
    "sorftime": {
      "url": "https://mcp.sorftime.com?key=YOUR_API_KEY"
    }
  }
}
```

## 获取 API Key

1. 访问 [Sorftime 官网](https://www.sorftime.com)
2. 注册账户并获取 API Key
3. 每月包含 30,000 次 API 调用

## 配置完成后

配置并重启 Cursor 后，可以使用以下方式调用：

```python
# 使用 MCP 资源工具
fetch_mcp_resource(
    server="sorftime",
    uri="asin/B0CC1MY968"
)
```

## 注意事项

- 配置后必须**完全重启 Cursor**才能加载 MCP 服务器
- MCP 服务器只在启动时初始化
- 使用环境变量存储敏感凭证，不要硬编码在配置文件中
