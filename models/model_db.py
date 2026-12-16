# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: model_db.py
@created: 2026/12/16 22:03 
@desc: 

"""
from typing import Any, Dict, Optional,Union

from pydantic import BaseModel, Field


class MysqlDB(BaseModel):
    """

    """
    user_name: str = Field(default="root", description="用户名")
    password: str = Field(default="1233456", description="密码")
    host: str = Field(default="172.17.0.1", description="host")
    port: int = Field(default=3306, description="port")
    database: str = Field(default="test", description="database")


class PostgresDB(BaseModel):
    """

    """
    user_name: str = Field(default="root", description="用户名")
    password: str = Field(default="1233456", description="密码")
    host: str = Field(default="172.17.0.1", description="host")
    port: int = Field(default=5432, description="port")
    database: str = Field(default="test", description="database")


class RedisDB(BaseModel):
    """

    """
    user_name: str = Field(default="root", description="用户名")
    password: str = Field(default="1233456", description="密码")
    host: str = Field(default="172.17.0.1", description="host")
    port: int = Field(default=6379, description="port")
    database: str = Field(default="0", description="database")


RoutingDBType = Union[MysqlDB, PostgresDB, RedisDB]



class RoutingDB(BaseModel):
    """

    """
    mysql:MysqlDB = Field(default_factory=MysqlDB)
    redis:RedisDB = Field(default_factory=RedisDB)
    postgres:PostgresDB = Field(default_factory=PostgresDB)

    @staticmethod
    def routing_db(name: str) -> RoutingDBType:
        """

        :param name:
        :return:
        """
        mapping = {
            "mysql": MysqlDB,
            "redis": RedisDB,
            "postgres": PostgresDB,
        }
        return mapping.get(name.lower(), MysqlDB)()




