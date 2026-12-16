# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: tool_runtime.py
@created: 2026/12/16 23:09 
@desc: 

"""
from langchain.tools import ToolRuntime
from langchain.tools import tool
from models import Context
from typing import Dict


@tool
def context_show(runtime: ToolRuntime[Context]) -> Dict:
    """
    展示上下文
    :param runtime:
    :return:
    """
    print("runtime.context", runtime.context)
    return {"status": True}
