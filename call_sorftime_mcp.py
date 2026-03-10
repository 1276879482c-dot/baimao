#!/usr/bin/env python3
"""
尝试调用 Sorftime MCP 工具获取 ASIN 数据
"""

import json
import os
import sys
import requests
from datetime import datetime

ASIN = "B0CWN2PGF8"
AMZ_SITE = "US"

# 尝试从环境变量获取 API Key
API_KEY = os.environ.get("SORFTIME_API_KEY", "")
MCP_URL = f"https://mcp.sorftime.com?key={API_KEY}" if API_KEY else None

def call_sorftime_tool(tool_name, arguments):
    """
    调用 Sorftime MCP 工具
    """
    if not MCP_URL:
        return {
            "error": "未配置 Sorftime API Key",
            "tool": tool_name,
            "arguments": arguments
        }
    
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments
        }
    }
    
    try:
        response = requests.post(
            MCP_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        return response.json()
    except Exception as e:
        return {
            "error": str(e),
            "tool": tool_name,
            "arguments": arguments
        }

def analyze_asin():
    """
    执行完整的 ASIN 分析
    """
    print(f"\n{'='*60}")
    print(f"Sorftime ASIN 产品调研分析")
    print(f"{'='*60}")
    print(f"ASIN: {ASIN}")
    print(f"站点: {AMZ_SITE}")
    print(f"分析时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")
    
    results = {}
    
    # 1. 获取产品基本信息
    print("1. 正在获取产品基本信息...")
    results["product_detail"] = call_sorftime_tool("product_detail", {
        "amzSite": AMZ_SITE,
        "asin": ASIN
    })
    print(f"   状态: {'成功' if 'error' not in results['product_detail'] else '失败'}")
    
    # 2. 获取产品评论
    print("2. 正在获取产品评论...")
    results["product_reviews"] = call_sorftime_tool("product_reviews", {
        "amzSite": AMZ_SITE,
        "asin": ASIN,
        "limit": 100
    })
    print(f"   状态: {'成功' if 'error' not in results['product_reviews'] else '失败'}")
    
    # 3. 获取流量关键词
    print("3. 正在获取流量关键词...")
    results["product_traffic_terms"] = call_sorftime_tool("product_traffic_terms", {
        "amzSite": AMZ_SITE,
        "asin": ASIN
    })
    print(f"   状态: {'成功' if 'error' not in results['product_traffic_terms'] else '失败'}")
    
    # 4. 获取竞争对手关键词
    print("4. 正在获取竞争对手关键词...")
    results["competitor_product_keywords"] = call_sorftime_tool("competitor_product_keywords", {
        "amzSite": AMZ_SITE,
        "asin": ASIN
    })
    print(f"   状态: {'成功' if 'error' not in results['competitor_product_keywords'] else '失败'}")
    
    # 5. 获取产品趋势
    print("5. 正在获取产品趋势...")
    results["product_trend"] = call_sorftime_tool("product_trend", {
        "amzSite": AMZ_SITE,
        "asin": ASIN,
        "timeRange": "1year"
    })
    print(f"   状态: {'成功' if 'error' not in results['product_trend'] else '失败'}")
    
    print(f"\n{'='*60}")
    print("分析完成")
    print(f"{'='*60}\n")
    
    return results

if __name__ == "__main__":
    results = analyze_asin()
    
    # 保存结果
    output_file = f"/workspace/sorftime_analysis_result_{ASIN}.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"结果已保存到: {output_file}")
    print("\n详细结果:")
    print(json.dumps(results, indent=2, ensure_ascii=False))
