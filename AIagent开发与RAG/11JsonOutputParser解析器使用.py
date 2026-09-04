from itertools import chain
from typing import Any

from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_community.chat_models.tongyi import  ChatTongyi
from  langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSerializable

str_parser = StrOutputParser()
json_parser = JsonOutputParser()

model = ChatTongyi(model="qwen3-max", streaming=True)

prompt_first = PromptTemplate.from_template(
    "我的朋友姓{lastname}, 生了一个{gender}, 请帮我起个名字。用JSON格式回复，key为name,value就是你起的名字，严格遵守格式"
)

prompt_second = PromptTemplate.from_template(
    "请算一下，叫{name}的人今后的运势如何"
)

chain: RunnableSerializable[dict[str, Any], str] = prompt_first | model | json_parser | prompt_second |model|str_parser

for chunk in chain.stream({"lastname": "张", "gender": "女儿"}):
    print(chunk, end="", flush=True)
