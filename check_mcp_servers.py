#!/usr/bin/env python3
"""
检查可用的 MCP 服务器
"""

import os
import json
import subprocess

def check_cursor_config():
    """检查 Cursor 配置文件"""
    config_paths = [
        os.path.expanduser("~/.cursor/mcp.json"),
        os.path.expanduser("~/.config/cursor/mcp.json"),
        ".cursor/mcp.json",
    ]
    
    for path in config_paths:
        if os.path.exists(path):
            print(f"找到配置文件: {path}")
            try:
                with open(path, 'r') as f:
                    config = json.load(f)
                    print(f"配置内容:\n{json.dumps(config, indent=2, ensure_ascii=False)}")
                    return config
            except Exception as e:
                print(f"读取配置文件失败: {e}")
    
    print("未找到 MCP 配置文件")
    return None

def check_env_vars():
    """检查环境变量"""
    mcp_vars = {k: v for k, v in os.environ.items() if 'MCP' in k.upper() or 'SORFTIME' in k.upper()}
    if mcp_vars:
        print("\n找到相关环境变量:")
        for k, v in mcp_vars.items():
            # 隐藏敏感信息
            if 'KEY' in k.upper() or 'TOKEN' in k.upper() or 'SECRET' in k.upper():
                print(f"  {k}: {'*' * min(len(v), 20)}")
            else:
                print(f"  {k}: {v}")
    else:
        print("\n未找到相关环境变量")
    return mcp_vars

if __name__ == "__main__":
    print("=" * 60)
    print("MCP 服务器配置检查")
    print("=" * 60)
    
    print("\n1. 检查配置文件...")
    config = check_cursor_config()
    
    print("\n2. 检查环境变量...")
    env_vars = check_env_vars()
    
    print("\n" + "=" * 60)
    print("检查完成")
    print("=" * 60)
