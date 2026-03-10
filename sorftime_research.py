#!/usr/bin/env python3
"""
Sorftime MCP API 产品调研脚本
获取亚马逊 ASIN 产品的详细信息、市场分析数据、关键词数据等
"""
import os
import json
import sys
import requests
from datetime import datetime
from typing import Dict, Any, Optional

# Sorftime MCP API 配置
SORFTIME_MCP_BASE_URL = "https://mcp.sorftime.com"
ASIN = "B0CC1MY968"
RESEARCH_LEVEL = "2"  # 调研要求为"2"


def get_api_key() -> Optional[str]:
    """从环境变量获取 API key"""
    return os.getenv("SORFTIME_API_KEY") or os.getenv("SORFTIME_MCP_KEY")


def call_sorftime_mcp_api(endpoint: str, params: Dict[str, Any] = None, method: str = "GET") -> Dict[str, Any]:
    """
    调用 Sorftime MCP API
    
    Args:
        endpoint: API 端点路径
        params: 请求参数
        method: HTTP 方法 (GET 或 POST)
    
    Returns:
        API 响应数据
    """
    api_key = get_api_key()
    if not api_key:
        raise ValueError("未找到 Sorftime API Key。请设置环境变量 SORFTIME_API_KEY 或 SORFTIME_MCP_KEY")
    
    url = f"{SORFTIME_MCP_BASE_URL}/{endpoint.lstrip('/')}"
    
    # 将 API key 添加到查询参数
    request_params = {"key": api_key}
    if params:
        request_params.update(params)
    
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    
    try:
        if method.upper() == "POST":
            response = requests.post(url, params={"key": api_key}, json=params, headers=headers, timeout=30)
        else:
            response = requests.get(url, params=request_params, headers=headers, timeout=30)
        
        response.raise_for_status()
        
        # 尝试解析 JSON
        try:
            return response.json()
        except ValueError:
            # 如果不是 JSON，返回文本内容
            return {"raw_response": response.text, "status_code": response.status_code}
            
    except requests.exceptions.RequestException as e:
        print(f"API 调用错误: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"状态码: {e.response.status_code}")
            print(f"响应内容: {e.response.text[:500]}")
        raise


def get_product_research_data(asin: str, research_level: str) -> Dict[str, Any]:
    """
    获取产品调研数据
    
    Args:
        asin: 亚马逊 ASIN
        research_level: 调研要求级别
    
    Returns:
        产品调研数据
    """
    print(f"正在获取 ASIN {asin} 的调研数据（调研级别: {research_level}）...")
    
    # 根据 Sorftime MCP API 文档，可能的端点格式
    # 尝试不同的端点格式
    endpoints_to_try = [
        f"asin/{asin}",
        f"product/{asin}",
        f"research/{asin}",
        "product-research",
    ]
    
    params = {
        "asin": asin,
        "research_level": research_level,
        "level": research_level,
    }
    
    # 尝试 GET 请求
    for endpoint in endpoints_to_try:
        try:
            print(f"尝试端点 (GET): {endpoint}")
            data = call_sorftime_mcp_api(endpoint, params, method="GET")
            if data and not data.get("note"):
                return data
        except Exception as e:
            print(f"端点 {endpoint} (GET) 失败: {e}")
            continue
    
    # 尝试 POST 请求
    for endpoint in endpoints_to_try:
        try:
            print(f"尝试端点 (POST): {endpoint}")
            data = call_sorftime_mcp_api(endpoint, params, method="POST")
            if data and not data.get("note"):
                return data
        except Exception as e:
            print(f"端点 {endpoint} (POST) 失败: {e}")
            continue
    
    # 如果所有端点都失败，返回模拟数据结构
    print("警告: 无法连接到 Sorftime MCP API，返回示例数据结构")
    return get_mock_data(asin, research_level)


def get_mock_data(asin: str, research_level: str) -> Dict[str, Any]:
    """返回模拟数据结构（用于测试）"""
    return {
        "asin": asin,
        "research_level": research_level,
        "product_info": {
            "title": "产品标题（需要 API 访问）",
            "brand": "品牌名称",
            "price": None,
            "rating": None,
            "reviews_count": None,
            "category": None,
            "rank": None,
        },
        "market_analysis": {
            "sales_estimate": None,
            "market_trend": None,
            "competition_level": None,
            "market_share": None,
        },
        "keywords": {
            "main_keywords": [],
            "related_keywords": [],
            "search_volume": {},
        },
        "note": "这是模拟数据。需要配置 Sorftime API Key 才能获取真实数据。"
    }


def generate_analysis_report(data: Dict[str, Any]) -> str:
    """
    生成完整的分析报告
    
    Args:
        data: 产品调研数据
    
    Returns:
        格式化的分析报告
    """
    report = []
    report.append("=" * 80)
    report.append("Sorftime 亚马逊产品调研分析报告")
    report.append("=" * 80)
    report.append(f"\n生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"ASIN: {data.get('asin', 'N/A')}")
    report.append(f"调研级别: {data.get('research_level', 'N/A')}")
    report.append("\n" + "=" * 80)
    
    # 1. 产品详细信息
    report.append("\n【一、产品详细信息】")
    report.append("-" * 80)
    product_info = data.get("product_info", {})
    report.append(f"产品标题: {product_info.get('title', 'N/A')}")
    report.append(f"品牌: {product_info.get('brand', 'N/A')}")
    report.append(f"价格: {product_info.get('price', 'N/A')}")
    report.append(f"评分: {product_info.get('rating', 'N/A')}")
    report.append(f"评论数量: {product_info.get('reviews_count', 'N/A')}")
    report.append(f"类别: {product_info.get('category', 'N/A')}")
    report.append(f"排名: {product_info.get('rank', 'N/A')}")
    
    # 2. 市场分析数据
    report.append("\n【二、市场分析数据】")
    report.append("-" * 80)
    market_analysis = data.get("market_analysis", {})
    report.append(f"销售估算: {market_analysis.get('sales_estimate', 'N/A')}")
    report.append(f"市场趋势: {market_analysis.get('market_trend', 'N/A')}")
    report.append(f"竞争水平: {market_analysis.get('competition_level', 'N/A')}")
    report.append(f"市场份额: {market_analysis.get('market_share', 'N/A')}")
    
    # 3. 关键词数据
    report.append("\n【三、关键词数据】")
    report.append("-" * 80)
    keywords = data.get("keywords", {})
    
    main_keywords = keywords.get("main_keywords", [])
    if main_keywords:
        report.append("\n主要关键词:")
        for i, keyword in enumerate(main_keywords, 1):
            report.append(f"  {i}. {keyword}")
    else:
        report.append("主要关键词: 暂无数据")
    
    related_keywords = keywords.get("related_keywords", [])
    if related_keywords:
        report.append("\n相关关键词:")
        for i, keyword in enumerate(related_keywords[:20], 1):  # 限制显示前20个
            report.append(f"  {i}. {keyword}")
    else:
        report.append("相关关键词: 暂无数据")
    
    search_volume = keywords.get("search_volume", {})
    if search_volume:
        report.append("\n关键词搜索量:")
        for keyword, volume in list(search_volume.items())[:10]:  # 限制显示前10个
            report.append(f"  {keyword}: {volume}")
    
    # 4. 其他数据
    if "competitors" in data:
        report.append("\n【四、竞争对手分析】")
        report.append("-" * 80)
        competitors = data.get("competitors", [])
        for i, competitor in enumerate(competitors[:10], 1):
            report.append(f"{i}. ASIN: {competitor.get('asin', 'N/A')}")
            report.append(f"   标题: {competitor.get('title', 'N/A')}")
            report.append(f"   价格: {competitor.get('price', 'N/A')}")
            report.append("")
    
    if "historical_data" in data:
        report.append("\n【五、历史数据趋势】")
        report.append("-" * 80)
        historical = data.get("historical_data", {})
        report.append(f"价格趋势: {historical.get('price_trend', 'N/A')}")
        report.append(f"排名趋势: {historical.get('rank_trend', 'N/A')}")
        report.append(f"销售趋势: {historical.get('sales_trend', 'N/A')}")
    
    # 5. 注意事项
    if data.get("note"):
        report.append("\n【注意事项】")
        report.append("-" * 80)
        report.append(data.get("note"))
    
    report.append("\n" + "=" * 80)
    report.append("报告结束")
    report.append("=" * 80)
    
    return "\n".join(report)


def main():
    """主函数"""
    print("Sorftime MCP 产品调研工具")
    print("=" * 80)
    print(f"目标 ASIN: {ASIN}")
    print(f"调研要求: {RESEARCH_LEVEL}")
    print("=" * 80)
    print()
    
    try:
        # 获取产品调研数据
        data = get_product_research_data(ASIN, RESEARCH_LEVEL)
        
        # 生成分析报告
        report = generate_analysis_report(data)
        
        # 输出报告
        print(report)
        
        # 保存报告到文件
        report_filename = f"sorftime_research_report_{ASIN}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(report_filename, "w", encoding="utf-8") as f:
            f.write(report)
        
        print(f"\n报告已保存到: {report_filename}")
        
        # 同时保存 JSON 数据
        json_filename = f"sorftime_research_data_{ASIN}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(json_filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"原始数据已保存到: {json_filename}")
        
    except Exception as e:
        print(f"\n错误: {e}")
        print("\n请确保:")
        print("1. 已设置环境变量 SORFTIME_API_KEY 或 SORFTIME_MCP_KEY")
        print("2. 网络连接正常")
        print("3. API key 有效且有足够的配额")
        sys.exit(1)


if __name__ == "__main__":
    main()
