#!/usr/bin/env python3
"""
Sorftime MCP ASIN 产品调研分析脚本
用于获取亚马逊 ASIN 的产品数据并进行分析
"""

import json
import os
import sys
import requests
from typing import Dict, Any, Optional

# Sorftime MCP API 配置
SORFTIME_MCP_BASE_URL = "https://mcp.sorftime.com"

def get_api_key() -> Optional[str]:
    """从环境变量获取 API key"""
    return os.getenv("SORFTIME_API_KEY") or os.getenv("SORFTIME_MCP_KEY")

def call_sorftime_mcp(method: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """
    调用 Sorftime MCP API
    
    Args:
        method: MCP 方法名（如 get_product_data）
        params: 方法参数
    
    Returns:
        API 响应数据
    """
    api_key = get_api_key()
    
    # 如果没有 API key，尝试使用 MCP 工具（如果已配置）
    if not api_key:
        # 尝试通过环境变量或其他方式获取
        # 如果仍然没有，将返回错误
        print("警告: 未找到 API key，尝试其他方式...")
        # 这里可以尝试调用 MCP 工具（如果已配置）
        raise ValueError("未找到 Sorftime API Key。请设置环境变量 SORFTIME_API_KEY 或 SORFTIME_MCP_KEY，或确保 MCP 服务器已正确配置")
    
    # MCP 协议通常使用 JSON-RPC 格式
    url = f"{SORFTIME_MCP_BASE_URL}?key={api_key}"
    
    payload = {
        "jsonrpc": "2.0",
        "method": method,
        "params": params,
        "id": 1
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
        result = response.json()
        
        # 处理 JSON-RPC 响应
        if "result" in result:
            return result["result"]
        elif "error" in result:
            raise Exception(f"MCP 错误: {result['error']}")
        else:
            return result
    except requests.exceptions.RequestException as e:
        print(f"API 调用错误: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"响应内容: {e.response.text}")
        raise

def get_product_data(asin: str, marketplace: str = "US") -> Dict[str, Any]:
    """
    获取产品数据
    
    Args:
        asin: 亚马逊 ASIN
        marketplace: 市场代码（默认 US）
    
    Returns:
        产品数据字典
    """
    return call_sorftime_mcp("get_product_data", {
        "asin": asin,
        "marketplace": marketplace
    })

def analyze_product(asin: str) -> Dict[str, Any]:
    """
    对 ASIN 进行产品调研分析
    
    Args:
        asin: 亚马逊 ASIN
    
    Returns:
        分析结果
    """
    print(f"正在获取 ASIN {asin} 的产品数据...")
    
    try:
        # 获取产品基础数据
        product_data = get_product_data(asin)
        
        # 这里可以根据"调研要求/提示词 2"进行具体分析
        # 目前先返回原始数据，后续可以根据要求进行格式化
        
        return {
            "asin": asin,
            "status": "success",
            "data": product_data
        }
    except Exception as e:
        return {
            "asin": asin,
            "status": "error",
            "error": str(e)
        }

if __name__ == "__main__":
    asin = "B0CC1MY968"
    
    print("=" * 60)
    print("Sorftime MCP ASIN 产品调研分析")
    print("=" * 60)
    print(f"目标 ASIN: {asin}")
    print(f"调研要求: 提示词 2")
    print("=" * 60)
    print()
    
    result = analyze_product(asin)
    
    # 输出结果
    print(json.dumps(result, indent=2, ensure_ascii=False))
