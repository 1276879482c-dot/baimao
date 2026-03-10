#!/usr/bin/env python3
"""
Sorftime ASIN 产品调研分析脚本
用于获取亚马逊 ASIN 的产品数据并进行分析
"""

import os
import sys
import json
import requests
from typing import Dict, Any, Optional

class SorftimeASINResearch:
    """Sorftime ASIN 产品调研类"""
    
    def __init__(self, api_key: Optional[str] = None):
        """
        初始化 Sorftime API 客户端
        
        Args:
            api_key: Sorftime API 密钥，如果为 None 则从环境变量获取
        """
        self.api_key = api_key or os.getenv('SORFTIME_API_KEY')
        if not self.api_key:
            raise ValueError("需要提供 Sorftime API Key。请设置环境变量 SORFTIME_API_KEY 或传入 api_key 参数")
        
        self.base_url = f"https://mcp.sorftime.com?key={self.api_key}"
        self.session = requests.Session()
    
    def get_asin_data(self, asin: str, marketplace: str = "US") -> Dict[str, Any]:
        """
        获取指定 ASIN 的产品数据
        
        Args:
            asin: 亚马逊产品 ASIN
            marketplace: 市场代码，默认为 US
        
        Returns:
            产品数据字典
        """
        # 注意：实际端点可能需要根据 Sorftime MCP API 文档调整
        # 这里提供一个基础框架
        try:
            # 尝试通过 MCP 协议访问
            # 实际实现需要根据 Sorftime MCP API 的具体规范
            response = self.session.post(
                self.base_url,
                json={
                    "method": "get_product_data",
                    "params": {
                        "asin": asin,
                        "marketplace": marketplace
                    }
                },
                headers={"Content-Type": "application/json"},
                timeout=30
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API 请求错误: {e}", file=sys.stderr)
            return {"error": str(e)}
    
    def analyze_product(self, asin: str, marketplace: str = "US") -> Dict[str, Any]:
        """
        对 ASIN 进行产品调研分析
        
        Args:
            asin: 亚马逊产品 ASIN
            marketplace: 市场代码
        
        Returns:
            分析结果字典
        """
        data = self.get_asin_data(asin, marketplace)
        
        if "error" in data:
            return data
        
        # 进行产品分析
        analysis = {
            "asin": asin,
            "marketplace": marketplace,
            "basic_info": self._extract_basic_info(data),
            "sales_metrics": self._extract_sales_metrics(data),
            "competitor_analysis": self._extract_competitor_info(data),
            "keyword_analysis": self._extract_keyword_info(data),
            "market_trends": self._extract_trends(data),
            "recommendations": self._generate_recommendations(data)
        }
        
        return analysis
    
    def _extract_basic_info(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """提取基本信息"""
        return {
            "title": data.get("title", "N/A"),
            "brand": data.get("brand", "N/A"),
            "price": data.get("price", "N/A"),
            "rating": data.get("rating", "N/A"),
            "review_count": data.get("review_count", "N/A"),
            "rank": data.get("rank", "N/A"),
            "category": data.get("category", "N/A")
        }
    
    def _extract_sales_metrics(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """提取销售指标"""
        return {
            "estimated_sales": data.get("estimated_sales", "N/A"),
            "sales_amount": data.get("sales_amount", "N/A"),
            "sales_volume": data.get("sales_volume", "N/A"),
            "price_trend": data.get("price_trend", "N/A")
        }
    
    def _extract_competitor_info(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """提取竞争对手信息"""
        return {
            "competitor_count": data.get("competitor_count", "N/A"),
            "market_share": data.get("market_share", "N/A"),
            "top_competitors": data.get("top_competitors", [])
        }
    
    def _extract_keyword_info(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """提取关键词信息"""
        return {
            "top_keywords": data.get("top_keywords", []),
            "keyword_rankings": data.get("keyword_rankings", {}),
            "trending_keywords": data.get("trending_keywords", [])
        }
    
    def _extract_trends(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """提取市场趋势"""
        return {
            "sales_trend": data.get("sales_trend", "N/A"),
            "price_trend": data.get("price_trend", "N/A"),
            "review_trend": data.get("review_trend", "N/A"),
            "rank_trend": data.get("rank_trend", "N/A")
        }
    
    def _generate_recommendations(self, data: Dict[str, Any]) -> list:
        """生成产品建议"""
        recommendations = []
        
        # 基于数据生成建议的逻辑
        if data.get("rating", 0) < 4.0:
            recommendations.append("产品评分较低，需要关注客户反馈")
        
        if data.get("review_count", 0) < 100:
            recommendations.append("评论数量较少，可能需要加强营销推广")
        
        return recommendations
    
    def format_report(self, analysis: Dict[str, Any], template: int = 2) -> str:
        """
        格式化分析报告
        
        Args:
            analysis: 分析结果字典
            template: 报告模板编号（用户提到的"调研要求/提示词：2"）
        
        Returns:
            格式化的报告字符串
        """
        if template == 2:
            # 模板 2：详细产品调研报告
            report = f"""
{'='*80}
亚马逊产品调研分析报告 - 模板 2
{'='*80}

【产品基本信息】
ASIN: {analysis.get('asin', 'N/A')}
市场: {analysis.get('marketplace', 'N/A')}
产品标题: {analysis.get('basic_info', {}).get('title', 'N/A')}
品牌: {analysis.get('basic_info', {}).get('brand', 'N/A')}
价格: {analysis.get('basic_info', {}).get('price', 'N/A')}
评分: {analysis.get('basic_info', {}).get('rating', 'N/A')} 星
评论数: {analysis.get('basic_info', {}).get('review_count', 'N/A')}
排名: {analysis.get('basic_info', {}).get('rank', 'N/A')}
类别: {analysis.get('basic_info', {}).get('category', 'N/A')}

【销售数据指标】
预估销量: {analysis.get('sales_metrics', {}).get('estimated_sales', 'N/A')}
销售额: {analysis.get('sales_metrics', {}).get('sales_amount', 'N/A')}
销量: {analysis.get('sales_metrics', {}).get('sales_volume', 'N/A')}
价格趋势: {analysis.get('sales_metrics', {}).get('price_trend', 'N/A')}

【竞争对手分析】
竞争对手数量: {analysis.get('competitor_analysis', {}).get('competitor_count', 'N/A')}
市场份额: {analysis.get('competitor_analysis', {}).get('market_share', 'N/A')}
主要竞争对手: {', '.join(str(c) for c in analysis.get('competitor_analysis', {}).get('top_competitors', []))}

【关键词分析】
主要关键词: {', '.join(str(k) for k in analysis.get('keyword_analysis', {}).get('top_keywords', []))}
关键词排名: {json.dumps(analysis.get('keyword_analysis', {}).get('keyword_rankings', {}), ensure_ascii=False, indent=2)}
趋势关键词: {', '.join(str(k) for k in analysis.get('keyword_analysis', {}).get('trending_keywords', []))}

【市场趋势分析】
销售趋势: {analysis.get('market_trends', {}).get('sales_trend', 'N/A')}
价格趋势: {analysis.get('market_trends', {}).get('price_trend', 'N/A')}
评论趋势: {analysis.get('market_trends', {}).get('review_trend', 'N/A')}
排名趋势: {analysis.get('market_trends', {}).get('rank_trend', 'N/A')}

【产品建议】
{chr(10).join(f'- {rec}' for rec in analysis.get('recommendations', []))}

{'='*80}
报告生成时间: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*80}
"""
        else:
            # 默认模板
            report = json.dumps(analysis, ensure_ascii=False, indent=2)
        
        return report


def main():
    """主函数"""
    asin = "B0CC1MY968"
    
    print(f"正在获取 ASIN {asin} 的产品数据...")
    
    try:
        # 尝试从环境变量获取 API key
        api_key = os.getenv('SORFTIME_API_KEY')
        
        if not api_key:
            print("错误: 未找到 SORFTIME_API_KEY 环境变量")
            print("\n请设置环境变量:")
            print("export SORFTIME_API_KEY='your_api_key_here'")
            print("\n或者直接在代码中提供 API key")
            return
        
        researcher = SorftimeASINResearch(api_key=api_key)
        analysis = researcher.analyze_product(asin)
        report = researcher.format_report(analysis, template=2)
        
        print(report)
        
        # 保存报告到文件
        output_file = f"/workspace/asin_{asin}_research_report.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"\n报告已保存到: {output_file}")
        
    except Exception as e:
        print(f"错误: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
