#!/usr/bin/env python3
"""
Sorftime MCP ASIN 产品调研分析工具
ASIN: B0CWN2PGF8
调研要求/提示词: 2
"""
import os
import json
import sys
import requests
from datetime import datetime
from typing import Dict, Any, Optional, List

# 配置
ASIN = "B0CWN2PGF8"
RESEARCH_LEVEL = "2"
SORFTIME_MCP_BASE_URL = "https://mcp.sorftime.com"

# Sorftime MCP 工具列表
MCP_TOOLS = {
    "product_details": "产品详情",
    "product_trends": "产品趋势",
    "product_reviews": "买家评论",
    "product_keywords": "产品关键词反查",
    "product_ranking": "产品排名趋势",
    "market_analysis": "市场分析",
    "category_top100": "类目Top100",
    "category_trends": "类目趋势",
    "keyword_research": "关键词研究",
    "ai_selection": "AI选品"
}


def get_api_key() -> Optional[str]:
    """获取 API key"""
    return (os.getenv("SORFTIME_API_KEY") or 
            os.getenv("SORFTIME_MCP_KEY") or
            os.getenv("SORFTIME_KEY"))


def call_sorftime_mcp_tool(tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """
    调用 Sorftime MCP 工具
    
    Args:
        tool_name: 工具名称
        params: 工具参数
    
    Returns:
        工具返回的数据
    """
    api_key = get_api_key()
    
    # 构建 MCP JSON-RPC 请求
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": params
        }
    }
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream"
    }
    
    url_params = {}
    if api_key:
        url_params["key"] = api_key
    
    try:
        # 尝试 MCP 标准 POST 请求
        response = requests.post(
            SORFTIME_MCP_BASE_URL,
            params=url_params,
            json=payload,
            headers=headers,
            timeout=30,
            stream=True  # 支持 SSE 流
        )
        
        if response.status_code == 200:
            content_type = response.headers.get('Content-Type', '')
            
            # 检查是否是 SSE 流
            if 'text/event-stream' in content_type:
                # 处理 SSE 流
                data_parts = []
                for line in response.iter_lines():
                    if line:
                        line_str = line.decode('utf-8')
                        if line_str.startswith('data: '):
                            try:
                                json_data = json.loads(line_str[6:])
                                data_parts.append(json_data)
                            except:
                                pass
                
                if data_parts:
                    # 合并所有数据部分
                    merged_data = {}
                    for part in data_parts:
                        if isinstance(part, dict):
                            merged_data.update(part)
                    return merged_data if merged_data else {"error": "SSE流数据为空"}
                return {"error": "无法解析SSE流数据"}
            
            # 尝试解析 JSON
            try:
                data = response.json()
                if "result" in data:
                    return data["result"]
                if "error" in data:
                    return {"error": data["error"]}
                return data
            except json.JSONDecodeError:
                # 如果不是 JSON，返回原始文本
                text = response.text[:500]
                return {
                    "error": "响应不是有效的JSON格式",
                    "content_type": content_type,
                    "response_preview": text
                }
        
        return {
            "error": f"HTTP {response.status_code}",
            "response": response.text[:200] if response.text else "无响应内容"
        }
        
    except Exception as e:
        return {
            "error": str(e),
            "note": "请确保 Sorftime MCP 服务器已配置并可用，或通过 Cursor MCP 功能直接调用"
        }


def analyze_asin(asin: str, research_level: str = "2") -> Dict[str, Any]:
    """
    分析指定的 ASIN
    
    Args:
        asin: 亚马逊产品 ASIN
        research_level: 调研要求级别
    
    Returns:
        分析结果
    """
    print(f"\n{'='*70}")
    print(f"【Sorftime 亚马逊产品调研分析报告】")
    print(f"{'='*70}")
    print(f"\nASIN: {asin}")
    print(f"调研要求/提示词: {research_level}")
    print(f"分析时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"\n{'='*70}\n")
    
    results = {
        "asin": asin,
        "research_level": research_level,
        "analysis_time": datetime.now().isoformat(),
        "data": {}
    }
    
    # 1. 获取产品详情
    print("1. 正在获取产品详情...")
    product_params = {"asin": asin}
    product_data = call_sorftime_mcp_tool("product_details", product_params)
    results["data"]["product_details"] = product_data
    print(f"   状态: {'✓ 成功' if 'error' not in product_data else '✗ 失败'}")
    if "error" in product_data:
        print(f"   错误: {product_data.get('error', '未知错误')}")
    
    # 2. 获取产品趋势
    print("\n2. 正在获取产品趋势...")
    trend_params = {"asin": asin}
    trend_data = call_sorftime_mcp_tool("product_trends", trend_params)
    results["data"]["product_trends"] = trend_data
    print(f"   状态: {'✓ 成功' if 'error' not in trend_data else '✗ 失败'}")
    
    # 3. 获取评论数据
    print("\n3. 正在获取买家评论...")
    review_params = {"asin": asin}
    review_data = call_sorftime_mcp_tool("product_reviews", review_params)
    results["data"]["product_reviews"] = review_data
    print(f"   状态: {'✓ 成功' if 'error' not in review_data else '✗ 失败'}")
    
    # 4. 获取关键词数据
    print("\n4. 正在获取关键词数据...")
    keyword_params = {"asin": asin}
    keyword_data = call_sorftime_mcp_tool("product_keywords", keyword_params)
    results["data"]["product_keywords"] = keyword_data
    print(f"   状态: {'✓ 成功' if 'error' not in keyword_data else '✗ 失败'}")
    
    # 5. 获取排名趋势
    print("\n5. 正在获取产品排名趋势...")
    ranking_params = {"asin": asin}
    ranking_data = call_sorftime_mcp_tool("product_ranking", ranking_params)
    results["data"]["product_ranking"] = ranking_data
    print(f"   状态: {'✓ 成功' if 'error' not in ranking_data else '✗ 失败'}")
    
    # 6. 获取市场分析
    print("\n6. 正在获取市场分析...")
    market_params = {"asin": asin}
    market_data = call_sorftime_mcp_tool("market_analysis", market_params)
    results["data"]["market_analysis"] = market_data
    print(f"   状态: {'✓ 成功' if 'error' not in market_data else '✗ 失败'}")
    
    return results


def generate_report(results: Dict[str, Any]) -> str:
    """生成格式化的分析报告"""
    report_lines = []
    report_lines.append("\n" + "="*70)
    report_lines.append("【Sorftime 亚马逊产品调研分析报告】")
    report_lines.append("="*70)
    report_lines.append(f"\nASIN: {results['asin']}")
    report_lines.append(f"调研要求/提示词: {results['research_level']}")
    report_lines.append(f"分析时间: {results['analysis_time']}")
    report_lines.append("\n" + "-"*70)
    report_lines.append("【分析内容】")
    report_lines.append("-"*70)
    
    data = results.get("data", {})
    
    # 产品详情
    if "product_details" in data:
        report_lines.append("\n1. 产品基本信息：")
        product = data["product_details"]
        if "error" not in product:
            report_lines.append(f"   {json.dumps(product, indent=2, ensure_ascii=False)}")
        else:
            report_lines.append(f"   ⚠️  {product.get('error', '获取失败')}")
    
    # 产品趋势
    if "product_trends" in data:
        report_lines.append("\n2. 产品趋势：")
        trends = data["product_trends"]
        if "error" not in trends:
            report_lines.append(f"   {json.dumps(trends, indent=2, ensure_ascii=False)}")
        else:
            report_lines.append(f"   ⚠️  {trends.get('error', '获取失败')}")
    
    # 评论数据
    if "product_reviews" in data:
        report_lines.append("\n3. 买家评论：")
        reviews = data["product_reviews"]
        if "error" not in reviews:
            report_lines.append(f"   {json.dumps(reviews, indent=2, ensure_ascii=False)}")
        else:
            report_lines.append(f"   ⚠️  {reviews.get('error', '获取失败')}")
    
    # 关键词数据
    if "product_keywords" in data:
        report_lines.append("\n4. 关键词数据：")
        keywords = data["product_keywords"]
        if "error" not in keywords:
            report_lines.append(f"   {json.dumps(keywords, indent=2, ensure_ascii=False)}")
        else:
            report_lines.append(f"   ⚠️  {keywords.get('error', '获取失败')}")
    
    # 排名趋势
    if "product_ranking" in data:
        report_lines.append("\n5. 产品排名趋势：")
        ranking = data["product_ranking"]
        if "error" not in ranking:
            report_lines.append(f"   {json.dumps(ranking, indent=2, ensure_ascii=False)}")
        else:
            report_lines.append(f"   ⚠️  {ranking.get('error', '获取失败')}")
    
    # 市场分析
    if "market_analysis" in data:
        report_lines.append("\n6. 市场分析：")
        market = data["market_analysis"]
        if "error" not in market:
            report_lines.append(f"   {json.dumps(market, indent=2, ensure_ascii=False)}")
        else:
            report_lines.append(f"   ⚠️  {market.get('error', '获取失败')}")
    
    report_lines.append("\n" + "="*70)
    
    return "\n".join(report_lines)


if __name__ == "__main__":
    # 检查 API key
    api_key = get_api_key()
    if not api_key:
        print("\n⚠️  警告：未找到 Sorftime API Key")
        print("请设置环境变量：SORFTIME_API_KEY 或 SORFTIME_MCP_KEY")
        print("\n注意：如果已通过 Cursor MCP 配置，请确保 MCP 服务器正在运行")
        print("="*70)
    
    # 执行分析
    results = analyze_asin(ASIN, RESEARCH_LEVEL)
    
    # 生成报告
    report = generate_report(results)
    print(report)
    
    # 保存结果
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_file = f"/workspace/sorftime_analysis_{ASIN}_{timestamp}.json"
    txt_file = f"/workspace/sorftime_analysis_{ASIN}_{timestamp}.txt"
    
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n✓ 分析结果已保存：")
    print(f"  - JSON: {json_file}")
    print(f"  - TXT:  {txt_file}")
    print("\n" + "="*70)
