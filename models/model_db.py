# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: model_db.py
@created: 2026/12/16 22:03 
@desc: 

"""
from typing import Any, Dict, Optional, Union
from pydantic import BaseModel, Field
from configs import mysql_config,postgres_config,redis_config




class MysqlDB(BaseModel):
    """

    """
    user_name: str = Field(default=mysql_config["user_name"], description="用户名")
    password: str = Field(default=mysql_config["password"], description="密码")
    host: str = Field(default=mysql_config["host"], description="host")
    port: int = Field(default=mysql_config["port"], description="port")
    database: str = Field(default=mysql_config["database"], description="database")


class PostgresDB(BaseModel):
    """

    """
    user_name: str = Field(default=postgres_config["user_name"], description="用户名")
    password: str = Field(default=postgres_config["password"], description="密码")
    host: str = Field(default=postgres_config["host"], description="host")
    port: int = Field(default=postgres_config["port"], description="port")
    database: str = Field(default=postgres_config["database"], description="database")


class RedisDB(BaseModel):
    """

    """
    user_name: str = Field(default=redis_config["user_name"], description="用户名")
    password: str = Field(default=redis_config["password"], description="密码")
    host: str = Field(default=redis_config["host"], description="host")
    port: int = Field(default=redis_config["port"], description="port")
    database: str = Field(default=redis_config["database"], description="database")


RoutingDBType = Union[MysqlDB, PostgresDB, RedisDB]


class RoutingDB(BaseModel):
    """

    """
    mysql: MysqlDB = Field(default_factory=MysqlDB)
    redis: RedisDB = Field(default_factory=RedisDB)
    postgres: PostgresDB = Field(default_factory=PostgresDB)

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
