# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: load_config.py
@created: 2026/12/16 23:45 
@desc: 

"""
import os
import tomllib
from typing import Dict


def _load_config(file: str=r"configs/config_local.toml") -> Dict:
    """

    :param file:
    :return:
    """
    if not os.path.exists(file):
        return {}
    with open(file, "rb") as f:
        config = tomllib.load(f)
    return config


_configs = _load_config()

if _configs["debug"]["debug"]:
    model_config:Dict = _configs["model_local"]
    mysql_config: Dict = _configs["mysql"]
    postgres_config: Dict = _configs["postgres"]
    redis_config: Dict = _configs["redis"]
    traceagent_config: Dict = _configs["TraceAgent"]
else:
    model_config:Dict = _configs["model_online"]
    mysql_config: Dict = _configs["mysql"]
    postgres_config: Dict = _configs["postgres"]
    redis_config: Dict = _configs["redis"]
    traceagent_config: Dict = _configs["TraceAgent"]
