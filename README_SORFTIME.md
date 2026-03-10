# Sorftime MCP 产品调研工具使用说明

## 概述

本工具用于通过 Sorftime MCP API 获取亚马逊产品的详细调研数据，包括：
- 产品详细信息（标题、价格、评分、评论等）
- 市场分析数据（销售估算、市场趋势、竞争水平等）
- 关键词数据（主要关键词、相关关键词、搜索量等）

## 配置要求

### 1. 获取 Sorftime API Key

要使用 Sorftime MCP API，您需要：
1. 访问 [Sorftime 官网](https://www.sorftime.com) 注册账户
2. 获取 API Key
3. 设置环境变量：

```bash
export SORFTIME_API_KEY="your_api_key_here"
# 或者
export SORFTIME_MCP_KEY="your_api_key_here"
```

### 2. 安装依赖

```bash
pip install requests
```

## 使用方法

### 基本用法

```bash
python3 sorftime_research.py
```

脚本会自动：
1. 获取 ASIN B0CC1MY968 的产品数据（调研级别：2）
2. 生成完整的分析报告
3. 保存报告到文件（TXT 和 JSON 格式）

### 自定义参数

编辑 `sorftime_research.py` 文件中的以下变量：

```python
ASIN = "B0CC1MY968"  # 目标产品 ASIN
RESEARCH_LEVEL = "2"  # 调研要求级别
```

## 输出文件

运行后会生成以下文件：

1. **sorftime_research_report_{ASIN}_{timestamp}.txt**
   - 格式化的文本报告，包含所有分析数据

2. **sorftime_research_data_{ASIN}_{timestamp}.json**
   - 原始 JSON 数据，便于程序处理

## 报告内容

报告包含以下部分：

1. **产品详细信息**
   - 产品标题、品牌、价格
   - 评分、评论数量
   - 类别、排名

2. **市场分析数据**
   - 销售估算
   - 市场趋势
   - 竞争水平
   - 市场份额

3. **关键词数据**
   - 主要关键词列表
   - 相关关键词列表
   - 关键词搜索量

4. **竞争对手分析**（如果可用）
   - 主要竞争对手信息

5. **历史数据趋势**（如果可用）
   - 价格趋势
   - 排名趋势
   - 销售趋势

## 故障排除

### 问题：未找到 API Key

**解决方案：**
- 确保已设置环境变量 `SORFTIME_API_KEY` 或 `SORFTIME_MCP_KEY`
- 检查 API Key 是否正确

### 问题：API 调用失败

**可能原因：**
1. API Key 无效或已过期
2. 网络连接问题
3. API 配额已用完
4. API 端点格式变更

**解决方案：**
- 检查 API Key 有效性
- 确认网络连接正常
- 查看 Sorftime 账户的 API 使用情况
- 参考 [Sorftime API 文档](https://www.sorftime.com/en-US/api)

### 问题：返回模拟数据

如果脚本返回模拟数据，说明：
- 无法连接到 Sorftime MCP API
- 需要配置有效的 API Key

## 技术支持

- Sorftime 官网：https://www.sorftime.com
- API 文档：https://www.sorftime.com/en-US/api
- MCP 服务：https://www.sorftime.com/en-US/mcp

## 注意事项

1. API 调用有速率限制，具体取决于您的订阅计划
2. 某些数据可能需要高级订阅才能访问
3. 确保遵守 Sorftime 的服务条款和使用限制
