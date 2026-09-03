from  langchain_community.llms.tongyi import Tongyi

llm = Tongyi(model = "qwen-max")
res1 = llm.invoke(input = "你是谁，你在干什么")
print(res1)

#流式输出

res2 = llm.stream(input = "你是谁？你在干什么呢")
for chunk in res2:
    print(chunk, end="", flush=True)