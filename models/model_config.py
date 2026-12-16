# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: model_config.py
@created: 2026/12/16 20:27 
@desc: 

"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, List, Any
from langchain_core.utils.uuid import uuid7
from configs import model_config



class ModelConfig(BaseModel):
    """

    """
    model: str = Field(default=model_config["name"], description="模型名")
    base_url: str = Field(default=model_config["base_url"], description="模型url")
    num_ctx: int = Field(default=model_config["num_ctx"], description="拉大上下文")
    num_predict: int = Field(default=model_config["num_predict"], description="限制输出长度，防止异常")
    temperature: float = Field(default=model_config["temperature"], description="温度")


class ConfigurableThreadID(BaseModel):
    """

    """
    thread_id:str = Field(default_factory=lambda: str(uuid7()),description="唯一标识")

class InvokeConfig(BaseModel):
    """

    """
    configurable:ConfigurableThreadID = Field(default_factory=ConfigurableThreadID)
    callbacks:List[Any] = Field(...)

    def to_dict(self):
        """

        :return:
        """
        return {
            k: v.model_dump() if isinstance(v, BaseModel) else v
            for k, v in self
        }



class BaseConfig(BaseModel):
    """

    """
    model: ModelConfig = Field(default_factory=ModelConfig, description="模型")
    debug: bool = False
    invoke_config:InvokeConfig
