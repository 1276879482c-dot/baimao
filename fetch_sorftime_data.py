#!/usr/bin/env python3
"""
Sorftime MCP API 调用脚本
用于获取亚马逊 ASIN 产品数据
使用 JSON-RPC 2.0 协议
"""
import os
import sys
import json
import requests
from typing import Optional, Dict, Any, List

def call_sorftime_tool(tool_name: str, arguments: Dict[str, Any], api_key: Optional[str] = None) -> Dict[str, Any]:
    """
    调用 Sorftime MCP 工具
    
    Args:
        tool_name: 工具名称（如 product_detail, product_trend 等）
        arguments: 工具参数
        api_key: API 认证密钥
    
    Returns:
        工具返回的数据
    """
    if not api_key:
        api_key = os.getenv('SORFTIME_API_KEY') or os.getenv('SORFTIME_KEY')
    
    if not api_key:
        return {"error": "需要 API 密钥，请设置 SORFTIME_API_KEY 环境变量"}
    
    base_url = f"https://mcp.sorftime.com?key={api_key}"
    
    # JSON-RPC 2.0 格式
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments
        }
    }
    
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Sorftime-MCP-Client/1.0"
    }
    
    try:
        response = requests.post(base_url, json=payload, headers=headers, timeout=30)
        if response.status_code == 200:
            result = response.json()
            if "result" in result:
                return result["result"]
            elif "error" in result:
                return {"error": result["error"]}
            return result
        else:
            return {"error": f"HTTP {response.status_code}: {response.text}"}
    except Exception as e:
        return {"error": f"请求失败: {str(e)}"}

def fetch_asin_data(asin: str, amz_site: str = "US", api_key: Optional[str] = None) -> Dict[str, Any]:
    """
    获取 ASIN 的完整产品数据
    
    Args:
        asin: 亚马逊产品 ASIN
        amz_site: 亚马逊站点（默认 US）
        api_key: API 认证密钥
    
    Returns:
        包含所有产品数据的字典
    """
    result = {
        "asin": asin,
        "amz_site": amz_site,
        "data": {}
    }
    
    # 获取产品详情
    print(f"正在获取产品详情...", file=sys.stderr)
    result["data"]["product_detail"] = call_sorftime_tool(
        "product_detail",
        {"amzSite": amz_site, "asin": asin},
        api_key
    )
    
    # 获取产品趋势
    print(f"正在获取产品趋势...", file=sys.stderr)
    result["data"]["product_trend"] = call_sorftime_tool(
        "product_trend",
        {"amzSite": amz_site, "asin": asin},
        api_key
    )
    
    # 获取产品评论
    print(f"正在获取产品评论...", file=sys.stderr)
    result["data"]["product_reviews"] = call_sorftime_tool(
        "product_reviews",
        {"amzSite": amz_site, "asin": asin},
        api_key
    )
    
    # 获取流量关键词
    print(f"正在获取流量关键词...", file=sys.stderr)
    result["data"]["product_traffic_terms"] = call_sorftime_tool(
        "product_traffic_terms",
        {"amzSite": amz_site, "asin": asin},
        api_key
    )
    
    return result

if __name__ == "__main__":
    asin = sys.argv[1] if len(sys.argv) > 1 else "B0CWN2PGF8"
    result = fetch_asin_data(asin)
    print(json.dumps(result, indent=2, ensure_ascii=False))
