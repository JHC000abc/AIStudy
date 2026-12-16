# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: model_ctx.py
@created: 2026/12/16 22:02 
@desc: 

"""
from pydantic import BaseModel, Field
from models.model_db import RoutingDB,RoutingDBType


class Context(BaseModel):
    """

    """
    user_id: str
    dbconfig: RoutingDBType = Field(default_factory=lambda :RoutingDB.routing_db("mysql"))


