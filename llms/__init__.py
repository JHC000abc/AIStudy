# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: __init__.py.py
@created: 2026/12/16 20:23 
@desc: 

"""
from llms.local_qwen import llm as local_llm_qwen
from llms.online_deepseek import llm as online_llm_deepseek
from models import BaseConfig, ModelConfig

__all__ = ['local_llm_qwen', 'online_llm_deepseek']


def routing_llm(config: BaseConfig):
    """

    :param config:
    :return:
    """
    if config.debug:
        return local_llm_qwen
    return online_llm_deepseek
