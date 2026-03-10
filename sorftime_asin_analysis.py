#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sorftime ASIN 产品调研分析脚本
用于分析亚马逊产品 ASIN: B0CC1MY968
"""

import os
import json
import requests
import sys
from typing import Dict, Any, Optional

# Sorftime API 配置
SORFTIME_API_BASE = "https://mcp.sorftime.com"
ASIN = "B0CC1MY968"

def get_api_key() -> Optional[str]:
    """获取 API Key"""
    return os.getenv("SORFTIME_API_KEY") or os.getenv("SORFTIME_KEY")

def call_sorftime_api(method: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """调用 Sorftime API"""
    api_key = get_api_key()
    if not api_key:
        return {"error": "未找到 SORFTIME_API_KEY 环境变量"}
    
    url = f"{SORFTIME_API_BASE}?key={api_key}"
    
    payload = {
        "method": method,
        "params": params
    }
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": f"API 调用失败: {str(e)}"}

def get_product_detail(asin: str) -> Dict[str, Any]:
    """获取产品详情"""
    return call_sorftime_api("product_detail", {"asin": asin})

def get_product_trend(asin: str) -> Dict[str, Any]:
    """获取产品趋势数据"""
    return call_sorftime_api("product_trend", {"asin": asin})

def get_product_reviews(asin: str, limit: int = 100) -> Dict[str, Any]:
    """获取产品评论"""
    return call_sorftime_api("product_reviews", {"asin": asin, "limit": limit})

def get_product_traffic_terms(asin: str) -> Dict[str, Any]:
    """获取产品流量关键词"""
    return call_sorftime_api("product_traffic_terms", {"asin": asin})

def analyze_product(data: Dict[str, Any]) -> str:
    """分析产品数据并生成报告"""
    report = []
    report.append("=" * 80)
    report.append("亚马逊产品调研分析报告")
    report.append("=" * 80)
    report.append(f"\nASIN: {ASIN}")
    report.append(f"分析时间: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("\n" + "-" * 80)
    
    # 产品基本信息
    if "data" in data.get("product_detail", {}):
        product = data["product_detail"]["data"]
        report.append("\n【产品基本信息】")
        report.append(f"产品标题: {product.get('title', 'N/A')}")
        report.append(f"品牌: {product.get('brand', 'N/A')}")
        report.append(f"价格: {product.get('price', 'N/A')}")
        report.append(f"评分: {product.get('rating', 'N/A')} ({product.get('review_count', 0)} 条评论)")
        report.append(f"排名: {product.get('rank', 'N/A')}")
        report.append(f"类别: {product.get('category', 'N/A')}")
        report.append(f"卖家: {product.get('seller', 'N/A')}")
        report.append(f"库存状态: {product.get('availability', 'N/A')}")
    
    # 趋势分析
    if "data" in data.get("product_trend", {}):
        trend = data["product_trend"]["data"]
        report.append("\n【销售趋势分析】")
        if "sales" in trend:
            report.append(f"销售趋势: {trend['sales']}")
        if "price" in trend:
            report.append(f"价格趋势: {trend['price']}")
        if "rank" in trend:
            report.append(f"排名趋势: {trend['rank']}")
    
    # 评论分析
    if "data" in data.get("product_reviews", {}):
        reviews = data["product_reviews"]["data"]
        report.append("\n【用户评论分析】")
        report.append(f"评论总数: {len(reviews) if isinstance(reviews, list) else 'N/A'}")
        if isinstance(reviews, list) and len(reviews) > 0:
            avg_rating = sum(r.get('rating', 0) for r in reviews) / len(reviews)
            report.append(f"平均评分: {avg_rating:.2f}")
    
    # 关键词分析
    if "data" in data.get("traffic_terms", {}):
        terms = data["traffic_terms"]["data"]
        report.append("\n【流量关键词分析】")
        if isinstance(terms, list):
            report.append(f"主要关键词数量: {len(terms)}")
            for i, term in enumerate(terms[:10], 1):
                report.append(f"  {i}. {term.get('keyword', 'N/A')} - 流量: {term.get('traffic', 'N/A')}")
    
    # 错误信息
    errors = []
    for key, value in data.items():
        if isinstance(value, dict) and "error" in value:
            errors.append(f"{key}: {value['error']}")
    
    if errors:
        report.append("\n【错误信息】")
        for error in errors:
            report.append(f"  - {error}")
    
    report.append("\n" + "=" * 80)
    return "\n".join(report)

def main():
    """主函数"""
    print("正在获取产品数据...")
    
    # 获取各项数据
    data = {
        "product_detail": get_product_detail(ASIN),
        "product_trend": get_product_trend(ASIN),
        "product_reviews": get_product_reviews(ASIN),
        "traffic_terms": get_product_traffic_terms(ASIN)
    }
    
    # 生成分析报告
    report = analyze_product(data)
    print("\n" + report)
    
    # 保存报告到文件
    output_file = f"/workspace/asin_{ASIN}_analysis_report.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(f"\n报告已保存到: {output_file}")
    
    # 保存原始数据
    data_file = f"/workspace/asin_{ASIN}_raw_data.json"
    with open(data_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"原始数据已保存到: {data_file}")

if __name__ == "__main__":
    main()
