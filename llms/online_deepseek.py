# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: online_deepseek.py
@created: 2026/12/16 20:37 
@desc: 

"""
from langchain_ollama import ChatOllama


llm = ChatOllama(
    model="qwen2.5:3b",
    base_url="http://172.17.0.1:11434",
    num_ctx=8192,  # 拉大上下文
    num_predict=512,  # 限制输出长度，防止异常
    temperature=0.7,
)