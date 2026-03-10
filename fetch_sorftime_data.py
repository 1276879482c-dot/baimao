#!/usr/bin/env python3
"""
尝试通过多种方式获取 Sorftime ASIN 数据
"""

import json
import sys
import os
import requests
from urllib.parse import quote

def try_fetch_asin_data(asin="B0CC1MY968"):
    """
    尝试获取 ASIN 数据
    """
    print(f"正在尝试获取 ASIN {asin} 的数据...")
    print("=" * 60)
    
    # 方法1: 尝试通过环境变量获取 API Key
    api_key = os.getenv("SORFTIME_API_KEY") or os.getenv("SORFTIME_KEY")
    
    if api_key:
        print(f"✓ 找到 API Key: {api_key[:10]}...")
        try:
            # 尝试调用 Sorftime API
            url = f"https://mcp.sorftime.com/api/asin/{asin}"
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            print(f"API 调用失败: {e}")
    else:
        print("⚠ 未找到 SORFTIME_API_KEY 环境变量")
    
    # 方法2: 尝试其他可能的端点
    print("\n尝试其他方式...")
    
    return None

if __name__ == "__main__":
    asin = sys.argv[1] if len(sys.argv) > 1 else "B0CC1MY968"
    result = try_fetch_asin_data(asin)
    
    if result:
        print("\n✓ 成功获取数据:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("\n⚠ 无法获取数据，需要配置 Sorftime MCP 服务器或 API Key")
