#!/usr/bin/env python3
"""
Sorftime MCP 客户端 - 使用 MCP SDK 访问 Sorftime MCP 服务器
"""
import os
import json
import asyncio
from typing import Dict, Any, Optional

try:
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    MCP_AVAILABLE = True
except ImportError:
    MCP_AVAILABLE = False
    print("警告: MCP SDK 未安装。请运行: pip install mcp")


async def get_sorftime_data_via_mcp(asin: str, research_level: str) -> Optional[Dict[str, Any]]:
    """
    通过 MCP 协议获取 Sorftime 数据
    
    Args:
        asin: 产品 ASIN
        research_level: 调研级别
    
    Returns:
        产品数据字典
    """
    if not MCP_AVAILABLE:
        return None
    
    # MCP 服务器配置
    # 注意: 这需要根据实际的 Sorftime MCP 服务器配置进行调整
    server_params = StdioServerParameters(
        command="npx",
        args=["-y", "@sorftime/mcp-server"],  # 假设的包名，需要根据实际情况调整
        env=os.environ.copy()
    )
    
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                # 初始化会话
                await session.initialize()
                
                # 调用 MCP 工具获取产品数据
                # 注意: 工具名称需要根据实际的 Sorftime MCP 服务器调整
                result = await session.call_tool(
                    "get_product_research",
                    arguments={
                        "asin": asin,
                        "research_level": research_level
                    }
                )
                
                return result.content if result else None
                
    except Exception as e:
        print(f"MCP 客户端错误: {e}")
        return None


def main():
    """主函数"""
    asin = "B0CC1MY968"
    research_level = "2"
    
    print("尝试通过 MCP 协议访问 Sorftime...")
    
    if not MCP_AVAILABLE:
        print("MCP SDK 不可用，请使用 HTTP API 方式")
        return
    
    try:
        data = asyncio.run(get_sorftime_data_via_mcp(asin, research_level))
        if data:
            print("成功获取数据:")
            print(json.dumps(data, ensure_ascii=False, indent=2))
        else:
            print("未能通过 MCP 获取数据")
    except Exception as e:
        print(f"错误: {e}")


if __name__ == "__main__":
    main()
