#!/usr/bin/env python3
"""
Sorftime MCP ASIN 调研脚本
尝试调用 Sorftime MCP API 获取产品数据
"""
import json
import sys
import os
import requests
from typing import Dict, Any, Optional

ASIN = "B0CWN2PGF8"
AMZ_SITE = "US"  # 默认美国站点

def parse_sse_response(content: str) -> Dict:
    """解析 SSE 格式响应"""
    lines = content.strip().split('\n')
    result = {}
    for line in lines:
        if line.startswith('data: '):
            json_str = line[6:]  # 移除 "data: " 前缀
            try:
                data = json.loads(json_str)
                if 'result' in data:
                    result = data['result']
                    if 'content' in result and isinstance(result['content'], list):
                        # 提取文本内容
                        texts = []
                        for item in result['content']:
                            if isinstance(item, dict) and 'text' in item:
                                texts.append(item['text'])
                        if texts:
                            result['text'] = '\n'.join(texts)
                return result if result else data
            except json.JSONDecodeError:
                pass
    return {"error": "无法解析 SSE 响应", "raw": content[:500]}

def call_sorftime_mcp_tool(tool_name: str, arguments: Dict[str, Any], api_key: Optional[str] = None) -> Dict:
    """
    调用 Sorftime MCP 工具
    """
    # 尝试从环境变量获取 API key
    if not api_key:
        api_key = os.environ.get('SORFTIME_API_KEY') or os.environ.get('SORFTIME_KEY') or os.environ.get('MCP_SORFTIME_KEY')
    
    if not api_key:
        # 如果没有 API key，尝试不带 key 的调用（可能已通过其他方式认证）
        url = "https://mcp.sorftime.com"
    else:
        url = f"https://mcp.sorftime.com?key={api_key}"
    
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
            url,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        if response.status_code == 200:
            # 处理 SSE 格式响应
            content = response.text
            if not content:
                return {"error": "响应内容为空"}
            
            # 解析 SSE 格式
            parsed = parse_sse_response(content)
            
            # 检查是否有认证错误
            if isinstance(parsed, dict):
                if parsed.get('text') == "Authentication required" or parsed.get('isError'):
                    return {"error": "需要 API key 认证", "message": parsed.get('text', 'Authentication required')}
            
            return parsed
        else:
            return {"error": f"HTTP {response.status_code}: {response.text[:500]}"}
    except Exception as e:
        return {"error": str(e)}

def get_product_detail(asin: str, amz_site: str = "US") -> Dict:
    """获取产品详情"""
    return call_sorftime_mcp_tool("product_detail", {
        "amzSite": amz_site,
        "asin": asin
    })

def get_product_reviews(asin: str, amz_site: str = "US", limit: int = 100) -> Dict:
    """获取产品评论"""
    return call_sorftime_mcp_tool("product_reviews", {
        "amzSite": amz_site,
        "asin": asin,
        "limit": limit
    })

def get_product_traffic_terms(asin: str, amz_site: str = "US") -> Dict:
    """获取流量关键词"""
    return call_sorftime_mcp_tool("product_traffic_terms", {
        "amzSite": amz_site,
        "asin": asin
    })

def get_product_trend(asin: str, amz_site: str = "US") -> Dict:
    """获取产品趋势"""
    return call_sorftime_mcp_tool("product_trend", {
        "amzSite": amz_site,
        "asin": asin
    })

def main():
    print(f"开始调研 ASIN: {ASIN}")
    print("=" * 50)
    
    results = {}
    
    # 1. 获取产品详情
    print("\n1. 获取产品详情...")
    detail = get_product_detail(ASIN, AMZ_SITE)
    results["detail"] = detail
    print(json.dumps(detail, indent=2, ensure_ascii=False)[:500])
    
    # 2. 获取产品评论
    print("\n2. 获取产品评论...")
    reviews = get_product_reviews(ASIN, AMZ_SITE)
    results["reviews"] = reviews
    print(json.dumps(reviews, indent=2, ensure_ascii=False)[:500])
    
    # 3. 获取流量关键词
    print("\n3. 获取流量关键词...")
    traffic_terms = get_product_traffic_terms(ASIN, AMZ_SITE)
    results["traffic_terms"] = traffic_terms
    print(json.dumps(traffic_terms, indent=2, ensure_ascii=False)[:500])
    
    # 4. 获取产品趋势
    print("\n4. 获取产品趋势...")
    trend = get_product_trend(ASIN, AMZ_SITE)
    results["trend"] = trend
    print(json.dumps(trend, indent=2, ensure_ascii=False)[:500])
    
    # 保存结果
    with open(f"/workspace/sorftime_result_{ASIN}.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n结果已保存到: /workspace/sorftime_result_{ASIN}.json")

if __name__ == "__main__":
    main()
