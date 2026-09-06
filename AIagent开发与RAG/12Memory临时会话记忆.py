from langchain_community.chat_models import ChatTongyi
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory

model = ChatTongyi(model="qwen3-max")

prompt = PromptTemplate.from_template(
    "{chat_history},{input}"
)

str_parser = StrOutputParser()

base_chain = prompt | model | str_parser

store = {}

def get_history(session_id):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

conversation_chain = RunnableWithMessageHistory(
    base_chain,
    get_history,
    input_message_key="input",
    history_messages_key="chat_history"
)

if __name__ == "__main__":
    session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }

    res = conversation_chain.invoke({"input": "小刚有两只猫"}, config=session_config)
    print("第一次执行: ", res)

    res = conversation_chain.invoke({"input": "小刚有一只狗"}, config=session_config)
    print("第二次执行: ", res)
    res = conversation_chain.invoke({"input": "告诉我总共有几只宠物？"}, config=session_config)
    print("第三次执行: ", res)