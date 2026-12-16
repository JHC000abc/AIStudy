# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: util_safe_traceagent.py
@created: 2026/12/16 21:40 
@desc: 

"""
import inspect
from functools import wraps
from typing import Any
from langchain_core.callbacks import BaseCallbackHandler

def _to_dict(obj: Any, key: str) -> dict:
    if isinstance(obj, dict):
        return obj
    if obj is None:
        return {}
    # 关键：将列表、Command对象等非字典类型包装成字典
    return {key: obj}

def wrap_trace_handler(handler: BaseCallbackHandler) -> BaseCallbackHandler:
    """包装 TraceAgent 回调，修复 LangChain 1.x 下的类型校验错误。"""
    orig_start = handler.on_chain_start
    orig_end = handler.on_chain_end

    # 包装 on_chain_start，处理 inputs
    if inspect.iscoroutinefunction(orig_start):
        @wraps(orig_start)
        async def safe_start(serialized, inputs, *, run_id, **kwargs):
            safe_inputs = _to_dict(inputs, "inputs")
            return await orig_start(serialized, safe_inputs, run_id=run_id, **kwargs)
    else:
        @wraps(orig_start)
        def safe_start(serialized, inputs, *, run_id, **kwargs):
            safe_inputs = _to_dict(inputs, "inputs")
            return orig_start(serialized, safe_inputs, run_id=run_id, **kwargs)

    # 包装 on_chain_end，处理 outputs，消除序列化警告
    if inspect.iscoroutinefunction(orig_end):
        @wraps(orig_end)
        async def safe_end(outputs, *, run_id, **kwargs):
            safe_outputs = _to_dict(outputs, "outputs")
            return await orig_end(safe_outputs, run_id=run_id, **kwargs)
    else:
        @wraps(orig_end)
        def safe_end(outputs, *, run_id, **kwargs):
            safe_outputs = _to_dict(outputs, "outputs")
            return orig_end(safe_outputs, run_id=run_id, **kwargs)

    handler.on_chain_start = safe_start
    handler.on_chain_end = safe_end
    return handler