#!/usr/bin/env python3
"""
Sorftime MCP ASIN 完整调研脚本
获取产品详情、销量趋势、关键词排名、差评分析、Q&A、旺季时间等信息
"""
import json
import sys
import os
import requests
from typing import Dict, Any, Optional, List
from datetime import datetime
from collections import Counter
import re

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
            timeout=60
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
    print(f"  调用 product_detail...")
    return call_sorftime_mcp_tool("product_detail", {
        "amzSite": amz_site,
        "asin": asin
    })

def get_product_reviews(asin: str, amz_site: str = "US", limit: int = 100) -> Dict:
    """获取产品评论"""
    print(f"  调用 product_reviews (limit={limit})...")
    return call_sorftime_mcp_tool("product_reviews", {
        "amzSite": amz_site,
        "asin": asin,
        "limit": limit
    })

def get_product_traffic_terms(asin: str, amz_site: str = "US") -> Dict:
    """获取流量关键词"""
    print(f"  调用 product_traffic_terms...")
    return call_sorftime_mcp_tool("product_traffic_terms", {
        "amzSite": amz_site,
        "asin": asin
    })

def get_product_trend(asin: str, amz_site: str = "US") -> Dict:
    """获取产品趋势（销量、价格、排名）"""
    print(f"  调用 product_trend...")
    return call_sorftime_mcp_tool("product_trend", {
        "amzSite": amz_site,
        "asin": asin
    })

def get_product_qa(asin: str, amz_site: str = "US") -> Dict:
    """获取产品 Q&A"""
    print(f"  调用 product_qa...")
    return call_sorftime_mcp_tool("product_qa", {
        "amzSite": amz_site,
        "asin": asin
    })

def analyze_negative_reviews(reviews_data: Dict) -> Dict:
    """分析差评关键词"""
    if "error" in reviews_data:
        return {"error": reviews_data.get("error")}
    
    # 提取评论内容
    reviews = []
    if isinstance(reviews_data, dict):
        # 尝试不同的数据结构
        if "reviews" in reviews_data:
            reviews = reviews_data["reviews"]
        elif "data" in reviews_data:
            reviews = reviews_data["data"]
        elif isinstance(reviews_data.get("content"), list):
            reviews = reviews_data["content"]
    
    if not reviews:
        return {"error": "未找到评论数据"}
    
    # 筛选差评（评分 <= 3）
    negative_reviews = []
    for review in reviews:
        if isinstance(review, dict):
            rating = review.get("rating") or review.get("star") or review.get("stars")
            if rating and isinstance(rating, (int, float)) and rating <= 3:
                text = review.get("text") or review.get("content") or review.get("reviewText") or review.get("body")
                if text:
                    negative_reviews.append({
                        "rating": rating,
                        "text": text
                    })
    
    if not negative_reviews:
        return {"message": "未找到差评", "total_reviews": len(reviews)}
    
    # 提取关键词（简单方法：提取常见负面词汇）
    negative_keywords = [
        "bad", "poor", "terrible", "awful", "disappointed", "waste", "broken",
        "defective", "not work", "doesn't work", "don't buy", "return",
        "refund", "cheap", "low quality", "fall apart", "damaged",
        "wrong", "missing", "slow", "fast", "small", "big", "heavy", "light"
    ]
    
    keyword_counts = Counter()
    for review in negative_reviews:
        text_lower = review["text"].lower()
        for keyword in negative_keywords:
            if keyword in text_lower:
                keyword_counts[keyword] += 1
    
    # 提取高频词汇（2-4个字符的常见词）
    words = []
    for review in negative_reviews:
        text_words = re.findall(r'\b\w{3,15}\b', review["text"].lower())
        words.extend(text_words)
    
    word_counts = Counter(words)
    # 过滤掉常见停用词
    stop_words = {"the", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "this", "that", "it", "is", "was", "are", "were", "be", "been", "have", "has", "had", "do", "does", "did", "will", "would", "could", "should", "may", "might", "can", "cannot"}
    filtered_words = {word: count for word, count in word_counts.items() if word not in stop_words and count >= 2}
    top_words = dict(Counter(filtered_words).most_common(20))
    
    return {
        "total_reviews": len(reviews),
        "negative_reviews_count": len(negative_reviews),
        "negative_reviews_percentage": round(len(negative_reviews) / len(reviews) * 100, 2) if reviews else 0,
        "negative_keywords": dict(keyword_counts.most_common(20)),
        "top_words_in_negative_reviews": top_words,
        "sample_negative_reviews": negative_reviews[:5]  # 前5条差评样本
    }

def extract_product_info(detail_data: Dict) -> Dict:
    """从产品详情中提取结构化信息"""
    if "error" in detail_data:
        return {"error": detail_data.get("error")}
    
    # 尝试不同的数据结构
    product = {}
    if isinstance(detail_data, dict):
        if "product" in detail_data:
            product = detail_data["product"]
        elif "data" in detail_data:
            product = detail_data["data"]
        else:
            product = detail_data
    
    result = {
        "title": product.get("title") or product.get("productTitle") or product.get("name"),
        "brand": product.get("brand") or product.get("brandName"),
        "price": product.get("price") or product.get("currentPrice") or product.get("priceAmount"),
        "rating": product.get("rating") or product.get("averageRating") or product.get("stars"),
        "review_count": product.get("reviewCount") or product.get("reviewsCount") or product.get("totalReviews"),
        "bsr_rank": product.get("bsr") or product.get("bestSellerRank") or product.get("rank"),
        "first_available_date": product.get("firstAvailableDate") or product.get("availableDate") or product.get("launchDate"),
        "in_stock": product.get("inStock") or product.get("availability"),
        "dimensions": product.get("dimensions") or product.get("productDimensions"),
        "weight": product.get("weight") or product.get("productWeight"),
        "asin": product.get("asin") or ASIN
    }
    
    return result

def extract_trend_info(trend_data: Dict) -> Dict:
    """从趋势数据中提取月销量和历史趋势"""
    if "error" in trend_data:
        return {"error": trend_data.get("error")}
    
    # 尝试不同的数据结构
    trend = {}
    if isinstance(trend_data, dict):
        if "trend" in trend_data:
            trend = trend_data["trend"]
        elif "data" in trend_data:
            trend = trend_data["data"]
        else:
            trend = trend_data
    
    # 提取销量数据
    sales_data = trend.get("sales") or trend.get("salesData") or trend.get("monthlySales") or []
    price_data = trend.get("price") or trend.get("priceData") or trend.get("priceHistory") or []
    rank_data = trend.get("rank") or trend.get("rankData") or trend.get("bsrHistory") or []
    
    # 计算平均月销量
    monthly_sales = []
    if sales_data:
        for item in sales_data:
            if isinstance(item, dict):
                sales = item.get("sales") or item.get("count") or item.get("quantity")
                month = item.get("month") or item.get("date") or item.get("period")
                if sales:
                    monthly_sales.append({"month": month, "sales": sales})
    
    avg_monthly_sales = sum([s["sales"] for s in monthly_sales]) / len(monthly_sales) if monthly_sales else 0
    
    return {
        "monthly_sales": monthly_sales[-12:] if len(monthly_sales) > 12 else monthly_sales,  # 最近12个月
        "average_monthly_sales": round(avg_monthly_sales, 2),
        "price_history": price_data[-12:] if len(price_data) > 12 else price_data,
        "rank_history": rank_data[-12:] if len(rank_data) > 12 else rank_data,
        "peak_season": analyze_peak_season(monthly_sales) if monthly_sales else None
    }

def analyze_peak_season(sales_data: List[Dict]) -> Dict:
    """分析旺季时间"""
    if not sales_data:
        return None
    
    # 按月份分组
    monthly_totals = {}
    for item in sales_data:
        month = item.get("month")
        if month:
            # 提取月份（假设格式为 YYYY-MM 或类似）
            month_key = str(month)[:7] if len(str(month)) >= 7 else str(month)
            if month_key not in monthly_totals:
                monthly_totals[month_key] = 0
            monthly_totals[month_key] += item.get("sales", 0)
    
    if not monthly_totals:
        return None
    
    # 找出销量最高的月份
    sorted_months = sorted(monthly_totals.items(), key=lambda x: x[1], reverse=True)
    peak_months = sorted_months[:3]  # 前3个旺季月份
    
    return {
        "peak_months": [{"month": month, "sales": sales} for month, sales in peak_months],
        "all_monthly_sales": dict(monthly_totals)
    }

def extract_keyword_rankings(traffic_data: Dict) -> Dict:
    """提取核心词排名和自然流量词"""
    if "error" in traffic_data:
        return {"error": traffic_data.get("error")}
    
    # 尝试不同的数据结构
    traffic = {}
    if isinstance(traffic_data, dict):
        if "traffic" in traffic_data:
            traffic = traffic_data["traffic"]
        elif "data" in traffic_data:
            traffic = traffic_data["data"]
        elif "keywords" in traffic_data:
            traffic = traffic_data
        else:
            traffic = traffic_data
    
    keywords = traffic.get("keywords") or traffic.get("terms") or traffic.get("trafficTerms") or []
    
    # 分类关键词
    core_keywords = []  # 核心词（通常排名较高）
    organic_keywords = []  # 自然流量词
    
    for kw in keywords:
        if isinstance(kw, dict):
            rank = kw.get("rank") or kw.get("position") or kw.get("ranking")
            keyword = kw.get("keyword") or kw.get("term") or kw.get("query")
            traffic_type = kw.get("type") or kw.get("trafficType")
            
            if keyword:
                kw_info = {
                    "keyword": keyword,
                    "rank": rank,
                    "traffic": kw.get("traffic") or kw.get("searchVolume"),
                    "type": traffic_type
                }
                
                # 根据排名判断（排名1-10为核心词，其他为自然流量词）
                if rank and isinstance(rank, (int, float)) and rank <= 10:
                    core_keywords.append(kw_info)
                else:
                    organic_keywords.append(kw_info)
    
    # 按排名排序
    core_keywords.sort(key=lambda x: x.get("rank") or 999)
    organic_keywords.sort(key=lambda x: x.get("rank") or 999)
    
    return {
        "core_keywords": core_keywords[:20],  # 前20个核心词
        "organic_keywords": organic_keywords[:50],  # 前50个自然流量词
        "total_keywords": len(keywords)
    }

def extract_qa_info(qa_data: Dict) -> Dict:
    """提取 Q&A 信息"""
    if "error" in qa_data:
        return {"error": qa_data.get("error")}
    
    # 尝试不同的数据结构
    qa = {}
    if isinstance(qa_data, dict):
        if "qa" in qa_data:
            qa = qa_data["qa"]
        elif "data" in qa_data:
            qa = qa_data["data"]
        elif "questions" in qa_data:
            qa = qa_data
        else:
            qa = qa_data
    
    questions = qa.get("questions") or qa.get("qa") or qa.get("items") or []
    
    qa_list = []
    for item in questions:
        if isinstance(item, dict):
            question = item.get("question") or item.get("questionText")
            answer = item.get("answer") or item.get("answerText")
            if question:
                qa_list.append({
                    "question": question,
                    "answer": answer,
                    "date": item.get("date") or item.get("createdDate"),
                    "helpful": item.get("helpful") or item.get("helpfulCount")
                })
    
    # 分析常见问题主题
    question_topics = []
    for qa_item in qa_list:
        question_lower = qa_item["question"].lower()
        # 简单主题分类
        if any(word in question_lower for word in ["size", "dimension", "measure"]):
            question_topics.append("尺寸")
        elif any(word in question_lower for word in ["color", "colour"]):
            question_topics.append("颜色")
        elif any(word in question_lower for word in ["material", "fabric"]):
            question_topics.append("材质")
        elif any(word in question_lower for word in ["shipping", "delivery", "arrive"]):
            question_topics.append("配送")
        elif any(word in question_lower for word in ["return", "refund"]):
            question_topics.append("退换货")
        else:
            question_topics.append("其他")
    
    topic_counts = Counter(question_topics)
    
    return {
        "total_qa": len(qa_list),
        "qa_list": qa_list[:20],  # 前20个Q&A
        "question_topics": dict(topic_counts),
        "top_questions": [qa["question"] for qa in sorted(qa_list, key=lambda x: x.get("helpful", 0), reverse=True)[:10]]
    }

def main():
    print(f"开始调研 ASIN: {ASIN}")
    print("=" * 80)
    
    results = {
        "asin": ASIN,
        "amz_site": AMZ_SITE,
        "research_date": datetime.now().isoformat(),
        "data": {}
    }
    
    # 1. 获取产品详情
    print("\n1. 获取产品详情...")
    detail_raw = get_product_detail(ASIN, AMZ_SITE)
    detail_info = extract_product_info(detail_raw)
    results["data"]["product_detail"] = detail_info
    if "error" not in detail_info:
        print(f"  ✓ 标题: {detail_info.get('title', 'N/A')}")
        print(f"  ✓ 品牌: {detail_info.get('brand', 'N/A')}")
        print(f"  ✓ 价格: {detail_info.get('price', 'N/A')}")
        print(f"  ✓ 评分: {detail_info.get('rating', 'N/A')}")
        print(f"  ✓ 评论数: {detail_info.get('review_count', 'N/A')}")
    else:
        print(f"  ✗ 错误: {detail_info.get('error')}")
    
    # 2. 获取产品趋势（月销量和历史趋势）
    print("\n2. 获取月销量和历史趋势...")
    trend_raw = get_product_trend(ASIN, AMZ_SITE)
    trend_info = extract_trend_info(trend_raw)
    results["data"]["sales_trend"] = trend_info
    if "error" not in trend_info:
        print(f"  ✓ 平均月销量: {trend_info.get('average_monthly_sales', 'N/A')}")
        print(f"  ✓ 销量数据点: {len(trend_info.get('monthly_sales', []))}")
        if trend_info.get("peak_season"):
            print(f"  ✓ 旺季月份: {[m['month'] for m in trend_info['peak_season']['peak_months']]}")
    else:
        print(f"  ✗ 错误: {trend_info.get('error')}")
    
    # 3. 获取流量关键词（核心词排名和自然流量词）
    print("\n3. 获取核心词排名和自然流量词...")
    traffic_raw = get_product_traffic_terms(ASIN, AMZ_SITE)
    keyword_info = extract_keyword_rankings(traffic_raw)
    results["data"]["keyword_rankings"] = keyword_info
    if "error" not in keyword_info:
        print(f"  ✓ 核心词数量: {len(keyword_info.get('core_keywords', []))}")
        print(f"  ✓ 自然流量词数量: {len(keyword_info.get('organic_keywords', []))}")
        if keyword_info.get("core_keywords"):
            print(f"  ✓ 核心词示例: {[kw['keyword'] for kw in keyword_info['core_keywords'][:5]]}")
    else:
        print(f"  ✗ 错误: {keyword_info.get('error')}")
    
    # 4. 获取产品评论并分析差评关键词
    print("\n4. 获取产品评论并分析差评关键词...")
    reviews_raw = get_product_reviews(ASIN, AMZ_SITE, limit=100)
    negative_analysis = analyze_negative_reviews(reviews_raw)
    results["data"]["negative_review_analysis"] = negative_analysis
    if "error" not in negative_analysis:
        print(f"  ✓ 总评论数: {negative_analysis.get('total_reviews', 'N/A')}")
        print(f"  ✓ 差评数量: {negative_analysis.get('negative_reviews_count', 'N/A')}")
        print(f"  ✓ 差评比例: {negative_analysis.get('negative_reviews_percentage', 'N/A')}%")
        if negative_analysis.get("negative_keywords"):
            print(f"  ✓ 差评关键词: {list(negative_analysis['negative_keywords'].keys())[:10]}")
    else:
        print(f"  ✗ 错误: {negative_analysis.get('error')}")
    
    # 5. 获取 Q&A 分析
    print("\n5. 获取 Q&A 分析...")
    qa_raw = get_product_qa(ASIN, AMZ_SITE)
    qa_info = extract_qa_info(qa_raw)
    results["data"]["qa_analysis"] = qa_info
    if "error" not in qa_info:
        print(f"  ✓ Q&A 总数: {qa_info.get('total_qa', 'N/A')}")
        print(f"  ✓ 问题主题分布: {qa_info.get('question_topics', {})}")
    else:
        print(f"  ✗ 错误: {qa_info.get('error')}")
    
    # 6. 旺季时间（已在趋势分析中包含）
    print("\n6. 旺季时间分析...")
    if results["data"].get("sales_trend") and "error" not in results["data"]["sales_trend"]:
        peak_season = results["data"]["sales_trend"].get("peak_season")
        if peak_season:
            print(f"  ✓ 旺季月份: {[m['month'] for m in peak_season['peak_months']]}")
        else:
            print("  ⚠ 未找到旺季数据")
    else:
        print("  ⚠ 未找到销量趋势数据")
    
    # 保存完整结果
    output_file = f"/workspace/sorftime_result_{ASIN}.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n{'=' * 80}")
    print(f"调研完成！结果已保存到: {output_file}")
    
    # 生成摘要报告
    print("\n" + "=" * 80)
    print("调研摘要报告")
    print("=" * 80)
    
    detail = results["data"].get("product_detail", {})
    if "error" not in detail:
        print(f"\n【产品基本信息】")
        print(f"  ASIN: {ASIN}")
        print(f"  标题: {detail.get('title', 'N/A')}")
        print(f"  品牌: {detail.get('brand', 'N/A')}")
        print(f"  价格: {detail.get('price', 'N/A')}")
        print(f"  评分: {detail.get('rating', 'N/A')} ({detail.get('review_count', 'N/A')} 条评论)")
        print(f"  BSR排名: {detail.get('bsr_rank', 'N/A')}")
        print(f"  上架时间: {detail.get('first_available_date', 'N/A')}")
        print(f"  库存状态: {detail.get('in_stock', 'N/A')}")
        print(f"  尺寸: {detail.get('dimensions', 'N/A')}")
        print(f"  重量: {detail.get('weight', 'N/A')}")
    
    trend = results["data"].get("sales_trend", {})
    if "error" not in trend:
        print(f"\n【销量趋势】")
        print(f"  平均月销量: {trend.get('average_monthly_sales', 'N/A')}")
        if trend.get("peak_season"):
            peak_months = [m['month'] for m in trend['peak_season']['peak_months']]
            print(f"  旺季月份: {', '.join(peak_months)}")
    
    keywords = results["data"].get("keyword_rankings", {})
    if "error" not in keywords:
        print(f"\n【关键词排名】")
        print(f"  核心词数量: {len(keywords.get('core_keywords', []))}")
        print(f"  自然流量词数量: {len(keywords.get('organic_keywords', []))}")
        if keywords.get("core_keywords"):
            core_kws = [kw['keyword'] for kw in keywords['core_keywords'][:5]]
            print(f"  核心词示例: {', '.join(core_kws)}")
    
    negative = results["data"].get("negative_review_analysis", {})
    if "error" not in negative:
        print(f"\n【差评分析】")
        print(f"  差评数量: {negative.get('negative_reviews_count', 'N/A')} ({negative.get('negative_reviews_percentage', 'N/A')}%)")
        if negative.get("negative_keywords"):
            neg_kws = list(negative['negative_keywords'].keys())[:10]
            print(f"  差评关键词: {', '.join(neg_kws)}")
    
    qa = results["data"].get("qa_analysis", {})
    if "error" not in qa:
        print(f"\n【Q&A分析】")
        print(f"  Q&A总数: {qa.get('total_qa', 'N/A')}")
        if qa.get("question_topics"):
            print(f"  问题主题: {qa['question_topics']}")

if __name__ == "__main__":
    main()
