#!/usr/bin/env python3
"""
Sorftime ASIN 产品调研分析脚本
ASIN: B0CC1MY968
"""

import os
import sys
import json
import requests
from typing import Dict, Any, Optional

def get_sorftime_data(asin: str, api_key: Optional[str] = None) -> Dict[str, Any]:
    """
    从 Sorftime API 获取 ASIN 数据
    """
    # 尝试从环境变量获取 API key
    if not api_key:
        api_key = os.getenv('SORFTIME_API_KEY') or os.getenv('SORFTIME_KEY')
    
    if not api_key:
        print("警告: 未找到 Sorftime API Key")
        print("请设置环境变量 SORFTIME_API_KEY 或 SORFTIME_KEY")
        return {}
    
    base_url = "https://mcp.sorftime.com"
    headers = {
        "Content-Type": "application/json",
    }
    
    # 尝试不同的端点
    endpoints = [
        f"/asin/{asin}",
        f"/product/{asin}",
        f"/api/v1/product/{asin}",
    ]
    
    for endpoint in endpoints:
        try:
            url = f"{base_url}{endpoint}"
            if api_key:
                url += f"?key={api_key}"
            
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            print(f"尝试端点 {endpoint} 时出错: {e}")
            continue
    
    return {}

def analyze_product(data: Dict[str, Any]) -> str:
    """
    根据调研要求/提示词 2 进行分析
    """
    if not data:
        return "无法获取产品数据，请检查 API key 配置。"
    
    analysis = []
    analysis.append("=" * 80)
    analysis.append("Sorftime 亚马逊产品调研分析报告")
    analysis.append("=" * 80)
    analysis.append(f"\nASIN: B0CC1MY968\n")
    
    # 基础信息
    if 'title' in data or 'product_title' in data:
        title = data.get('title') or data.get('product_title', 'N/A')
        analysis.append(f"产品标题: {title}\n")
    
    if 'brand' in data:
        analysis.append(f"品牌: {data['brand']}\n")
    
    if 'price' in data:
        analysis.append(f"价格: {data['price']}\n")
    
    # 销售数据
    if 'sales' in data or 'estimated_sales' in data:
        sales = data.get('sales') or data.get('estimated_sales', 'N/A')
        analysis.append(f"预估销量: {sales}\n")
    
    if 'revenue' in data or 'estimated_revenue' in data:
        revenue = data.get('revenue') or data.get('estimated_revenue', 'N/A')
        analysis.append(f"预估收入: {revenue}\n")
    
    # 排名信息
    if 'rank' in data or 'bsr' in data:
        rank = data.get('rank') or data.get('bsr', 'N/A')
        analysis.append(f"BSR排名: {rank}\n")
    
    if 'category' in data:
        analysis.append(f"类别: {data['category']}\n")
    
    # 评论数据
    if 'reviews' in data or 'review_count' in data:
        reviews = data.get('reviews') or data.get('review_count', 'N/A')
        analysis.append(f"评论数: {reviews}\n")
    
    if 'rating' in data or 'average_rating' in data:
        rating = data.get('rating') or data.get('average_rating', 'N/A')
        analysis.append(f"平均评分: {rating}\n")
    
    # 关键词数据
    if 'keywords' in data:
        analysis.append(f"\n关键词数据: {json.dumps(data['keywords'], ensure_ascii=False, indent=2)}\n")
    
    # 市场趋势
    if 'trend' in data or 'trends' in data:
        trend = data.get('trend') or data.get('trends', {})
        analysis.append(f"\n市场趋势: {json.dumps(trend, ensure_ascii=False, indent=2)}\n")
    
    # 竞争分析
    if 'competitors' in data:
        analysis.append(f"\n竞争对手分析: {json.dumps(data['competitors'], ensure_ascii=False, indent=2)}\n")
    
    # 完整数据（用于调试）
    analysis.append("\n" + "=" * 80)
    analysis.append("完整数据 (JSON):")
    analysis.append("=" * 80)
    analysis.append(json.dumps(data, ensure_ascii=False, indent=2))
    
    return "\n".join(analysis)

if __name__ == "__main__":
    asin = "B0CC1MY968"
    print(f"正在获取 ASIN {asin} 的数据...")
    
    data = get_sorftime_data(asin)
    
    if data:
        analysis = analyze_product(data)
        print(analysis)
        
        # 保存结果
        with open(f"/workspace/sorftime_analysis_{asin}.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        with open(f"/workspace/sorftime_analysis_{asin}.txt", "w", encoding="utf-8") as f:
            f.write(analysis)
        
        print(f"\n分析结果已保存到:")
        print(f"  - sorftime_analysis_{asin}.json")
        print(f"  - sorftime_analysis_{asin}.txt")
    else:
        print("无法获取数据。请确保:")
        print("1. Sorftime MCP 服务器已正确配置")
        print("2. 已设置 SORFTIME_API_KEY 环境变量")
        print("3. API key 有效且有权限访问该 ASIN 的数据")
