from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

llm = ChatTongyi(model="qwen3-max")

messages = [
    SystemMessage(content="你是一个边塞诗人"),
    HumanMessage(content="写一首唐诗"),
    AIMessage(content="锄禾日当午，汗滴禾下土，谁知盘中餐，粒粒皆辛苦"),
    HumanMessage(content="写一首诗，格式跟我上面的一样")
]

res = llm.stream(input=messages)
#注意，此时需要通过.content来获取内容
for chunk in res:
    print(chunk.content, end="", flush=True)