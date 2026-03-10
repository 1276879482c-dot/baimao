#!/usr/bin/env python3
"""
Sorftime MCP ASIN 产品调研分析工具
使用 Sorftime MCP API 获取亚马逊产品数据并生成分析报告
"""
import os
import json
import sys
import requests
from datetime import datetime
from typing import Dict, Any, Optional, List

# 配置
ASIN = "B0CC1MY968"
RESEARCH_LEVEL = "2"
SORFTIME_MCP_BASE_URL = "https://mcp.sorftime.com"

# Sorftime MCP 工具列表（根据文档）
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


def call_sorftime_tool(tool_name: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """
    调用 Sorftime MCP 工具
    
    Args:
        tool_name: 工具名称
        params: 工具参数
    
    Returns:
        工具返回的数据
    """
    api_key = get_api_key()
    if not api_key:
        return {"error": "未找到 API Key", "note": "请设置环境变量 SORFTIME_API_KEY"}
    
    # 构建请求 URL
    url = f"{SORFTIME_MCP_BASE_URL}"
    
    # MCP 协议通常使用 POST 请求，参数在 body 中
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
        "Accept": "application/json"
    }
    
    try:
        # 尝试 POST 请求（MCP 标准方式）
        response = requests.post(
            url,
            params={"key": api_key},
            json=payload,
            headers=headers,
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            if "result" in data:
                return data["result"]
            return data
        
        # 如果 POST 失败，尝试直接调用工具端点
        tool_url = f"{url}/tools/{tool_name}"
        response = requests.post(
            tool_url,
            params={"key": api_key},
            json=params,
            headers=headers,
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()
        
        return {
            "error": f"HTTP {response.status_code}",
            "message": response.text[:500]
        }
        
    except Exception as e:
        return {"error": str(e)}


def get_product_research_comprehensive(asin: str, research_level: str) -> Dict[str, Any]:
    """
    获取完整的产品调研数据
    
    Args:
        asin: 产品 ASIN
        research_level: 调研级别
    
    Returns:
        完整的产品调研数据
    """
    print(f"正在获取 ASIN {asin} 的完整调研数据（级别: {research_level}）...")
    
    result = {
        "asin": asin,
        "research_level": research_level,
        "timestamp": datetime.now().isoformat(),
        "data": {}
    }
    
    # 1. 获取产品详情
    print("1. 获取产品详情...")
    product_details = call_sorftime_tool("product_details", {"asin": asin})
    result["data"]["product_details"] = product_details
    
    # 2. 获取产品趋势
    print("2. 获取产品趋势...")
    product_trends = call_sorftime_tool("product_trends", {"asin": asin})
    result["data"]["product_trends"] = product_trends
    
    # 3. 获取买家评论
    print("3. 获取买家评论...")
    product_reviews = call_sorftime_tool("product_reviews", {"asin": asin, "limit": 10})
    result["data"]["product_reviews"] = product_reviews
    
    # 4. 获取产品关键词
    print("4. 获取产品关键词...")
    product_keywords = call_sorftime_tool("product_keywords", {"asin": asin})
    result["data"]["product_keywords"] = product_keywords
    
    # 5. 获取排名趋势
    print("5. 获取排名趋势...")
    product_ranking = call_sorftime_tool("product_ranking", {"asin": asin})
    result["data"]["product_ranking"] = product_ranking
    
    # 6. 获取市场分析
    print("6. 获取市场分析...")
    market_analysis = call_sorftime_tool("market_analysis", {"asin": asin})
    result["data"]["market_analysis"] = market_analysis
    
    return result


def generate_analysis_report(data: Dict[str, Any]) -> str:
    """生成分析报告"""
    report = []
    report.append("=" * 80)
    report.append("Sorftime 亚马逊产品调研分析报告")
    report.append("=" * 80)
    report.append(f"\n生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append(f"ASIN: {data.get('asin', 'N/A')}")
    report.append(f"调研级别: {data.get('research_level', 'N/A')}")
    report.append("\n" + "=" * 80)
    
    data_section = data.get("data", {})
    
    # 产品详情
    if "product_details" in data_section:
        report.append("\n【一、产品详细信息】")
        report.append("-" * 80)
        details = data_section["product_details"]
        if isinstance(details, dict):
            for key, value in details.items():
                if value and not isinstance(value, (dict, list)):
                    report.append(f"{key}: {value}")
        else:
            report.append(f"{details}")
    
    # 产品趋势
    if "product_trends" in data_section:
        report.append("\n【二、产品趋势分析】")
        report.append("-" * 80)
        trends = data_section["product_trends"]
        report.append(json.dumps(trends, ensure_ascii=False, indent=2))
    
    # 关键词数据
    if "product_keywords" in data_section:
        report.append("\n【三、关键词数据】")
        report.append("-" * 80)
        keywords = data_section["product_keywords"]
        report.append(json.dumps(keywords, ensure_ascii=False, indent=2))
    
    # 市场分析
    if "market_analysis" in data_section:
        report.append("\n【四、市场分析】")
        report.append("-" * 80)
        market = data_section["market_analysis"]
        report.append(json.dumps(market, ensure_ascii=False, indent=2))
    
    # 错误信息
    if "error" in str(data):
        report.append("\n【注意事项】")
        report.append("-" * 80)
        report.append("⚠️  需要配置 Sorftime API Key 才能获取真实数据")
        report.append("请设置环境变量: export SORFTIME_API_KEY='your_key'")
    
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
    
    # 检查 API key
    api_key = get_api_key()
    if not api_key:
        print("⚠️  警告: 未找到 Sorftime API Key")
        print("请设置环境变量: export SORFTIME_API_KEY='your_key'")
        print("或: export SORFTIME_MCP_KEY='your_key'")
        print()
        print("继续运行将返回示例数据结构...")
        print()
    
    try:
        # 获取产品调研数据
        data = get_product_research_comprehensive(ASIN, RESEARCH_LEVEL)
        
        # 生成报告
        report = generate_analysis_report(data)
        
        # 输出报告
        print("\n" + report)
        
        # 保存报告
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        report_file = f"sorftime_report_{ASIN}_{timestamp}.txt"
        json_file = f"sorftime_data_{ASIN}_{timestamp}.json"
        
        with open(report_file, "w", encoding="utf-8") as f:
            f.write(report)
        
        with open(json_file, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"\n✅ 报告已保存: {report_file}")
        print(f"✅ 数据已保存: {json_file}")
        
    except Exception as e:
        print(f"\n❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
