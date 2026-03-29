#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
网页爬虫脚本
接收参数：url 和 selector
输出格式：JSON
"""

import sys
import json
import requests
from bs4 import BeautifulSoup

def scrape_website(url, selector):
    """
    爬取网页内容
    
    Args:
        url: 目标网页 URL
        selector: CSS 选择器
    
    Returns:
        dict: 包含 status 和 data 的字典
    """
    try:
        # 发送 HTTP 请求，带请求头伪装
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # 解析 HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 使用 CSS 选择器提取元素
        elements = soup.select(selector)
        
        if not elements:
            return {
                "status": "error",
                "data": [],
                "message": "选择器未匹配到任何元素"
            }
        
        # 提取文本内容
        text_list = []
        for element in elements:
            text = element.get_text(strip=True)
            if text:  # 过滤空文本
                text_list.append(text)
        
        return {
            "status": "success",
            "data": text_list
        }
        
    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "data": [],
            "message": "请求超时"
        }
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "data": [],
            "message": f"网络请求失败: {str(e)}"
        }
    except Exception as e:
        return {
            "status": "error",
            "data": [],
            "message": f"爬虫执行失败: {str(e)}"
        }

def main():
    """
    主函数：接收命令行参数并执行爬虫
    """
    if len(sys.argv) != 3:
        print(json.dumps({
            "status": "error",
            "data": [],
            "message": "参数错误：需要 url 和 selector 两个参数"
        }))
        sys.exit(1)
    
    url = sys.argv[1]
    selector = sys.argv[2]
    
    result = scrape_website(url, selector)
    print(json.dumps(result, ensure_ascii=False))

if __name__ == "__main__":
    main()
