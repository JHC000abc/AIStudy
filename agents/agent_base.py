# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: agent_base.py
@created: 2026/12/16 20:44 
@desc: 

"""
from models import BaseConfig
from llms import routing_llm
from abc import ABC, abstractmethod
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver


class AgentBase(ABC):
    """

    """

    def __init__(self, config: BaseConfig):
        super(AgentBase, self).__init__()
        self.config = config
        self._llm = routing_llm(self.config)
        self.checkpointer = InMemorySaver()

    def create_agent(self, tools: list, *args, **kwargs):
        """

        :return:
        """
        agent = create_agent(
            model=self._llm,
            tools=tools,
            *args, **kwargs,
        )
        return agent

    @abstractmethod
    def invoke(self, *args, **kwargs):
        """

        :param args:
        :param kwargs:
        :return:
        """
