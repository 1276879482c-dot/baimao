#!/usr/bin/env python3
"""
Sorftime ASIN 产品调研分析脚本
用于获取亚马逊 ASIN 的详细产品数据

使用方法:
1. 设置环境变量: export SORFTIME_API_KEY=your_api_key
2. 运行脚本: python3 sorftime_asin_research.py B0CC1MY968
"""

import os
import sys
import json
import requests
from typing import Dict, Any, Optional

# Sorftime MCP API 端点
SORFTIME_API_BASE = "https://mcp.sorftime.com"

# 尝试从配置文件读取 API 密钥
def load_api_key_from_config() -> Optional[str]:
    """尝试从配置文件读取 API 密钥"""
    config_files = [
        os.path.expanduser("~/.sorftime/config.json"),
        ".sorftime_config.json",
        "sorftime_config.json"
    ]
    
    for config_file in config_files:
        if os.path.exists(config_file):
            try:
                with open(config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    return config.get("api_key") or config.get("SORFTIME_API_KEY")
            except Exception:
                continue
    return None

def get_asin_data(asin: str, api_key: Optional[str] = None) -> Dict[str, Any]:
    """
    获取指定 ASIN 的产品数据
    
    Args:
        asin: 亚马逊 ASIN 编号
        api_key: Sorftime API 密钥（可选，也可以从环境变量获取）
    
    Returns:
        包含产品数据的字典
    """
    if not api_key:
        api_key = os.getenv("SORFTIME_API_KEY") or load_api_key_from_config()
    
    if not api_key:
        return {
            "error": "需要 Sorftime API 密钥",
            "message": "请设置环境变量 SORFTIME_API_KEY 或通过参数传入 API 密钥",
            "配置说明": {
                "方法1": "设置环境变量: export SORFTIME_API_KEY=your_api_key",
                "方法2": "创建配置文件 ~/.sorftime/config.json 或 sorftime_config.json",
                "配置文件格式": {"api_key": "your_api_key"},
                "MCP服务器地址": "https://mcp.sorftime.com?key=${AUTH_KEY}",
                "获取API密钥": "访问 https://www.sorftime.com/en-US/mcp 注册并获取 API 密钥"
            }
        }
    
    # 构建 API 请求 URL
    api_url = f"{SORFTIME_API_BASE}?key={api_key}"
    
    # 准备请求数据
    payload = {
        "method": "get_asin_data",
        "params": {
            "asin": asin,
            "marketplace": "US"  # 默认使用美国市场
        }
    }
    
    try:
        response = requests.post(api_url, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {
            "error": "API 请求失败",
            "message": str(e),
            "提示": "请检查 API 密钥是否正确，以及网络连接是否正常"
        }

def analyze_product_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    分析产品数据并生成调研报告
    
    Args:
        data: 从 Sorftime API 获取的产品数据
    
    Returns:
        分析报告字典
    """
    if "error" in data:
        return data
    
    analysis = {
        "ASIN": data.get("asin", "未知"),
        "产品标题": data.get("title", "未知"),
        "品牌": data.get("brand", "未知"),
        "价格": data.get("price", "未知"),
        "评分": data.get("rating", "未知"),
        "评论数": data.get("review_count", "未知"),
        "BSR排名": data.get("bsr", "未知"),
        "类别": data.get("category", "未知"),
        "上架时间": data.get("launch_date", "未知"),
        "月销量估算": data.get("estimated_monthly_sales", "未知"),
        "关键词排名": data.get("keyword_rankings", []),
        "竞争分析": {
            "主要竞争对手": data.get("competitors", []),
            "市场趋势": data.get("market_trend", "未知")
        },
        "市场机会": data.get("market_opportunity", "未知")
    }
    
    return analysis

def main():
    """主函数"""
    # 从命令行参数获取 ASIN，如果没有则使用默认值
    asin = sys.argv[1] if len(sys.argv) > 1 else "B0CC1MY968"
    
    print(f"正在获取 ASIN {asin} 的产品数据...")
    print("-" * 50)
    
    # 获取产品数据
    product_data = get_asin_data(asin)
    
    if "error" in product_data:
        print("\n❌ 错误:", product_data.get("error"))
        print("📝 说明:", product_data.get("message"))
        if "配置说明" in product_data:
            print("\n⚙️  配置说明:")
            config_info = product_data["配置说明"]
            if isinstance(config_info, dict):
                for key, value in config_info.items():
                    print(f"  {key}: {value}")
            else:
                print(f"  {config_info}")
        print("\n💡 提示: 如果您使用的是 Cursor IDE，请在设置中配置 Sorftime MCP 服务器")
        sys.exit(1)
    
    # 分析数据
    analysis = analyze_product_data(product_data)
    
    # 输出分析结果
    print("\n" + "=" * 60)
    print("📊 产品调研分析报告")
    print("=" * 60 + "\n")
    print(json.dumps(analysis, ensure_ascii=False, indent=2))
    
    # 保存结果到文件
    output_file = f"asin_{asin}_analysis.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(analysis, f, ensure_ascii=False, indent=2)
    print(f"\n✅ 分析结果已保存到: {output_file}")
    
    return analysis

if __name__ == "__main__":
    main()
