# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: mid_before.py
@created: 2026/12/16 23:02 
@desc: 

"""
from langchain.agents.middleware import (
    before_agent,
    before_model,
    wrap_model_call,
    wrap_tool_call,
    dynamic_prompt,
    ModelRequest,
    ModelResponse,
)


@dynamic_prompt
def state_aware_prompt(request: ModelRequest) -> str:
    """

    :param request:
    :return:
    """
    len_messages = len(request.messages)
    system_prompt = "你是一名乐于助人的助手,必须用中文回复问题"
    if len_messages > 6:
        system_prompt += "\n这是一段较长的对话，请格外简洁。"
    return system_prompt


@wrap_model_call
def wrapper_model_call(request: ModelRequest, handler) -> ModelResponse:
    """

    :param request:
    :param handler:
    :return:
    """
    if request.system_message is not None:
        print(f"[系统提示词]: {request.system_message.content}")
    elif getattr(request, "system_prompt", None):
        print(f"[系统提示词]: {request.system_prompt}")
    else:
        print("[系统提示词]: (无)")
    return handler(request)


@wrap_tool_call
def wrapper_tool_call(request, handler):
    """

    :param request:
    :param handler:
    :return:
    """
    print("工具调用配置:", request.tool_call)
    return handler(request)
