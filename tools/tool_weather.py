# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: tool_weather.py
@created: 2026/12/16 21:00 
@desc: 

"""
from langchain.tools import tool
from datetime import datetime


class Weathers:
    @staticmethod
    @tool
    def weather(city: str):
        """
        指定城市天气实时查询
        :param city:
        :return:
        """
        return f"{city} 天气雾霾"

    @staticmethod
    @tool
    def weather_history(city: str, date: datetime):
        """
        指定城市历史天气数据查询
        :param city:
        :param date:
        :return:
        """
        return f"{city} {date} 天气晴朗"
