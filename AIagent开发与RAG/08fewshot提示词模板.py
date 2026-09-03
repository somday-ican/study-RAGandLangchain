from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
from langchain_community.llms.tongyi import Tongyi

example_template = PromptTemplate.from_template("单词{word}，反义词{antonym}")

example_data = [
    {"word": "大", "antonym": "小"},
    {"word": "上", "antonym": "下"}
]

few_shot_template = FewShotPromptTemplate(
    example_prompt = example_template,
    examples = example_data,
    prefix = "告诉我如下单词的反义词，我给你一些示例",
    suffix = "基于我给你的例子，告诉我{input_word}的反义词",
    input_variables = ["input_word"]
)
#注意这里传入参数用的是字典方式传入
prompt_txt = few_shot_template.invoke(input={"input_word": "左"}).to_string()

model = Tongyi(model="qwen-max")

print(model.invoke(input=prompt_txt))
