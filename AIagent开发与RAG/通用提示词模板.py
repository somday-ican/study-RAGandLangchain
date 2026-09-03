from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

prompt_template = PromptTemplate.from_template(
    "我的邻居姓{lastname}, 生了一个{gender},你帮我起一个名字，简短回答"
)

prompt_text = prompt_template.format(lastname = "张", gender = "女儿")
model = Tongyi(model = "qwen-max")


# res = model.invoke(input = prompt_text)
chain = prompt_template | model

res = chain.invoke(input={"lastname": "张", "gender": "女儿"})
print(res)