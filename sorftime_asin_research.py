#!/usr/bin/env python3
"""
Sorftime ASIN 产品调研分析脚本
ASIN: B0CC1MY968
"""

import os
import sys
import json
import requests
from typing import Dict, Any

def get_sorftime_data(asin: str, api_key: str = None) -> Dict[str, Any]:
    """
    调用 Sorftime API 获取 ASIN 数据
    """
    # Sorftime MCP API endpoint
    base_url = "https://mcp.sorftime.com"
    
    # 如果没有提供 API key，尝试从环境变量获取
    if not api_key:
        api_key = os.getenv("SORFTIME_API_KEY") or os.getenv("SORFTIME_KEY")
    
    if not api_key:
        print("错误: 未找到 Sorftime API Key")
        print("请设置环境变量 SORFTIME_API_KEY 或 SORFTIME_KEY")
        return None
    
    # 构建请求 URL
    url = f"{base_url}?key={api_key}"
    
    # 准备请求数据
    payload = {
        "method": "get_asin_data",
        "asin": asin,
        "marketplace": "US"  # 默认美国市场
    }
    
    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"API 请求失败: {e}")
        return None

def analyze_product_data(data: Dict[str, Any], research_template: str = "2") -> str:
    """
    根据调研要求分析产品数据
    research_template: "2" 表示使用模板2进行分析
    """
    if not data:
        return "无法获取产品数据"
    
    analysis = []
    analysis.append("=" * 80)
    analysis.append("Sorftime 亚马逊产品调研分析报告")
    analysis.append("=" * 80)
    analysis.append(f"\nASIN: {data.get('asin', 'N/A')}")
    analysis.append(f"分析模板: {research_template}")
    analysis.append("\n" + "-" * 80)
    
    # 基础产品信息
    if 'product_info' in data:
        info = data['product_info']
        analysis.append("\n【产品基础信息】")
        analysis.append(f"产品标题: {info.get('title', 'N/A')}")
        analysis.append(f"品牌: {info.get('brand', 'N/A')}")
        analysis.append(f"价格: ${info.get('price', 'N/A')}")
        analysis.append(f"评分: {info.get('rating', 'N/A')} / 5.0")
        analysis.append(f"评论数: {info.get('reviews_count', 'N/A')}")
        analysis.append(f"BSR排名: {info.get('bsr', 'N/A')}")
        analysis.append(f"类别: {info.get('category', 'N/A')}")
    
    # 销售数据
    if 'sales_data' in data:
        sales = data['sales_data']
        analysis.append("\n【销售数据分析】")
        analysis.append(f"预估月销量: {sales.get('estimated_monthly_sales', 'N/A')}")
        analysis.append(f"预估月销售额: ${sales.get('estimated_monthly_revenue', 'N/A')}")
        analysis.append(f"历史销量趋势: {sales.get('sales_trend', 'N/A')}")
    
    # 关键词数据
    if 'keywords' in data:
        keywords = data['keywords']
        analysis.append("\n【关键词分析】")
        analysis.append(f"主要关键词: {', '.join(keywords.get('main_keywords', [])[:10])}")
        analysis.append(f"搜索量: {keywords.get('search_volume', 'N/A')}")
        analysis.append(f"CPC价格: ${keywords.get('cpc', 'N/A')}")
    
    # 竞争分析
    if 'competition' in data:
        comp = data['competition']
        analysis.append("\n【竞争分析】")
        analysis.append(f"竞争激烈度: {comp.get('competition_level', 'N/A')}")
        analysis.append(f"主要竞争对手数量: {comp.get('competitor_count', 'N/A')}")
    
    # 市场趋势
    if 'market_trends' in data:
        trends = data['market_trends']
        analysis.append("\n【市场趋势分析】")
        analysis.append(f"市场增长趋势: {trends.get('growth_trend', 'N/A')}")
        analysis.append(f"季节性特征: {trends.get('seasonality', 'N/A')}")
    
    analysis.append("\n" + "=" * 80)
    analysis.append("分析完成时间: " + str(os.popen('date').read().strip()))
    analysis.append("=" * 80)
    
    return "\n".join(analysis)

def main():
    asin = "B0CC1MY968"
    research_template = "2"
    
    print(f"正在获取 ASIN {asin} 的产品数据...")
    data = get_sorftime_data(asin)
    
    if data:
        print("\n数据获取成功，正在生成分析报告...\n")
        report = analyze_product_data(data, research_template)
        print(report)
        
        # 保存报告到文件
        output_file = f"sorftime_analysis_{asin}.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"\n分析报告已保存到: {output_file}")
    else:
        print("\n无法获取产品数据。")
        print("\n提示:")
        print("1. 请确保已配置 Sorftime API Key")
        print("2. 或者使用 Sorftime MCP 服务器配置")
        print("3. 检查网络连接和 API 服务状态")

if __name__ == "__main__":
    main()
