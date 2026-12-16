# !/usr/bin/python3
# -*- coding:utf-8 -*-
"""
@author: JHC000abc@gmail.com
@file: main.py
@created: 2026/12/16 20:39 
@desc: 

"""
from traceagent import TraceAgent
from models import BaseConfig
from utils import wrap_trace_handler
from models.model_config import InvokeConfig
from agents import AgentTest
from langchain.messages import HumanMessage
from models import Context
from configs import traceagent_config

server_url = traceagent_config["url"]

invoke_config = InvokeConfig(
    callbacks=[
        wrap_trace_handler(TraceAgent(server_url=server_url).callback()),
    ],
)
config = BaseConfig(debug=True, invoke_config=invoke_config)

if __name__ == '__main__':
    question = "查询日本东京今天和昨天天气 并展示上下文"
    input = {"messages": [HumanMessage(content=question)]}
    context: Context = Context(user_id="1234567890")
    AgentTest(config).invoke(input, config.invoke_config, context)
