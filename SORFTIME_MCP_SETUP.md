# Sorftime MCP 配置说明

## 当前状态
⚠️ **Sorftime MCP 服务器未在当前环境中配置**

## 配置方法

### 方法 1: 在 Cursor 中配置 MCP 服务器（推荐）

在 Cursor 的 MCP 配置文件中添加以下配置：

```json
{
  "mcpServers": {
    "sorftime": {
      "type": "streamableHttp",
      "url": "https://mcp.sorftime.com?key=${SORFTIME_API_KEY}"
    }
  }
}
```

**配置步骤：**
1. 获取 Sorftime API Key（从 https://www.sorftime.com 注册/登录获取）
2. 在 Cursor 设置中找到 MCP 服务器配置
3. 添加上述配置，并将 `${SORFTIME_API_KEY}` 替换为您的实际 API Key
4. 重启 Cursor 或重新加载配置

### 方法 2: 使用 Python 脚本（临时方案）

如果暂时无法配置 MCP 服务器，可以使用提供的 Python 脚本：

```bash
# 设置 API Key
export SORFTIME_API_KEY='your_api_key_here'

# 运行脚本
python3 sorftime_asin_research.py
```

## 当前任务

**ASIN:** B0CC1MY968  
**调研模板:** 模板 2（详细产品调研报告）

## 下一步

请提供以下信息之一：
1. Sorftime API Key（用于配置 MCP 服务器或运行脚本）
2. 确认 MCP 服务器已配置（提供服务器名称）
3. 使用其他方式获取产品数据
