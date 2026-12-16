# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: agent_test.py
@created: 2026/12/16 20:50 
@desc: 

"""
from pydantic import BaseModel

from agents.agent_base import AgentBase
from models import BaseConfig
from tools import Weathers, context_show
from models import Context
from middlewares import wrapper_tool_call, wrapper_model_call, state_aware_prompt


class AgentTest(AgentBase):
    """

    """

    def __init__(self, config: BaseConfig):
        super(AgentTest, self).__init__(config)

    def invoke(self, *args, **kwargs):
        """

        :param args:
        :param kwargs:
        :return:
        """
        tools = [Weathers.weather, Weathers.weather_history, context_show]
        middleware = [
            state_aware_prompt, wrapper_tool_call, wrapper_model_call,
        ]

        agent = self.create_agent(
            tools,
            middleware=middleware,
            checkpointer=self.checkpointer,
            context_schema=Context,
            **kwargs,
        )
        input, config, context = args

        print("input", input)
        print("config", config)
        print("context", context)
        result = agent.invoke(
            input=input,
            config=config.to_dict(),
            context=context.model_dump(),
        )
        print("result", result)
        return result
