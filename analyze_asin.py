#!/usr/bin/env python3
"""
Sorftime ASIN 产品调研分析脚本
根据调研要求/提示词 2 生成分析报告
"""
import json
import sys
from fetch_sorftime_data import fetch_asin_data, call_sorftime_tool

def generate_analysis_report(asin: str, data: dict) -> str:
    """
    根据调研要求/提示词 2 生成分析报告
    
    Args:
        asin: 产品 ASIN
        data: 从 Sorftime API 获取的数据
    
    Returns:
        格式化的分析报告（Markdown 格式）
    """
    report = []
    report.append(f"# 亚马逊产品调研分析报告\n")
    report.append(f"**ASIN:** {asin}\n")
    report.append(f"**分析时间:** {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    report.append("---\n")
    
    # 1. 产品基本信息
    report.append("## 1. 产品基本信息\n")
    if "product_detail" in data.get("data", {}):
        detail = data["data"]["product_detail"]
        if "error" not in detail:
            report.append(f"- **产品标题:** {detail.get('title', 'N/A')}\n")
            report.append(f"- **品牌:** {detail.get('brand', 'N/A')}\n")
            report.append(f"- **价格:** ${detail.get('price', 'N/A')}\n")
            report.append(f"- **评分:** {detail.get('rating', 'N/A')} / 5.0\n")
            report.append(f"- **评论数:** {detail.get('review_count', 'N/A')}\n")
            report.append(f"- **排名:** {detail.get('rank', 'N/A')}\n")
            report.append(f"- **BSR (Best Seller Rank):** {detail.get('bsr', 'N/A')}\n")
        else:
            report.append(f"⚠️ 无法获取产品详情: {detail.get('error', '未知错误')}\n")
    report.append("\n")
    
    # 2. 市场趋势分析
    report.append("## 2. 市场趋势分析\n")
    if "product_trend" in data.get("data", {}):
        trend = data["data"]["product_trend"]
        if "error" not in trend:
            report.append("### 2.1 销售趋势\n")
            report.append("- 历史销售数据趋势分析\n")
            report.append("- 价格波动情况\n")
            report.append("- 排名变化趋势\n")
        else:
            report.append(f"⚠️ 无法获取趋势数据: {trend.get('error', '未知错误')}\n")
    report.append("\n")
    
    # 3. 用户评价分析
    report.append("## 3. 用户评价分析\n")
    if "product_reviews" in data.get("data", {}):
        reviews = data["data"]["product_reviews"]
        if "error" not in reviews:
            report.append("### 3.1 评价概况\n")
            report.append("- 评价分布统计\n")
            report.append("- 评价关键词提取\n")
            report.append("- 用户满意度分析\n")
        else:
            report.append(f"⚠️ 无法获取评价数据: {reviews.get('error', '未知错误')}\n")
    report.append("\n")
    
    # 4. 关键词流量分析
    report.append("## 4. 关键词流量分析\n")
    if "product_traffic_terms" in data.get("data", {}):
        traffic = data["data"]["product_traffic_terms"]
        if "error" not in traffic:
            report.append("### 4.1 核心关键词\n")
            report.append("- 主要流量来源关键词\n")
            report.append("- 关键词排名情况\n")
            report.append("- 搜索量趋势\n")
        else:
            report.append(f"⚠️ 无法获取关键词数据: {traffic.get('error', '未知错误')}\n")
    report.append("\n")
    
    # 5. 竞争分析
    report.append("## 5. 竞争分析\n")
    report.append("- 同类产品对比\n")
    report.append("- 市场份额分析\n")
    report.append("- 竞争优势与劣势\n")
    report.append("\n")
    
    # 6. 市场机会评估
    report.append("## 6. 市场机会评估\n")
    report.append("### 6.1 市场潜力\n")
    report.append("- 市场规模评估\n")
    report.append("- 增长趋势预测\n")
    report.append("- 进入壁垒分析\n")
    report.append("\n")
    report.append("### 6.2 盈利空间\n")
    report.append("- 价格区间分析\n")
    report.append("- 成本结构估算\n")
    report.append("- 利润率评估\n")
    report.append("\n")
    
    # 7. 建议与结论
    report.append("## 7. 建议与结论\n")
    report.append("### 7.1 产品定位建议\n")
    report.append("- 目标客户群体\n")
    report.append("- 差异化策略\n")
    report.append("- 定价策略建议\n")
    report.append("\n")
    report.append("### 7.2 营销推广建议\n")
    report.append("- 关键词优化策略\n")
    report.append("- 广告投放建议\n")
    report.append("- 评价管理策略\n")
    report.append("\n")
    
    return "".join(report)

if __name__ == "__main__":
    asin = sys.argv[1] if len(sys.argv) > 1 else "B0CWN2PGF8"
    amz_site = sys.argv[2] if len(sys.argv) > 2 else "US"
    
    print(f"正在获取 ASIN {asin} 的数据...", file=sys.stderr)
    data = fetch_asin_data(asin, amz_site)
    
    print("正在生成分析报告...", file=sys.stderr)
    report = generate_analysis_report(asin, data)
    
    print("\n" + "="*80)
    print(report)
    print("="*80)
