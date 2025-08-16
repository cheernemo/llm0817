#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LLM0817 项目主入口文件
"""

import os
from dotenv import load_dotenv

def main():
    """主函数"""
    print("欢迎使用 LLM0817 项目！")
    print("这是一个用于学习和实验大语言模型的项目。")
    
    # 加载环境变量
    load_dotenv()
    
    # 检查环境变量
    api_key = os.getenv("API_KEY")
    if api_key:
        print("API密钥已配置")
    else:
        print("请配置API_KEY环境变量")
    
    print("项目初始化完成！")

if __name__ == "__main__":
    main() 