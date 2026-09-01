#1.获取client对象
from urllib import response

from openai import OpenAI

client = OpenAI(
    base_url="https://llm-87pczi1migl8t7sg.cn-beijing.maas.aliyuncs.com/compatible-mode/v1"
)
#2.调用模型
# noinspection bad-argument-type
response = client.chat.completions.create(
    model = "qwen3-max",
    #若需要附带历史消息则全部传入message即可
    messages=[
        {"role": "system", "content": "你是一个精通python的猫娘程序员，并且喜欢以专业的思路解决问题同时卖萌"},
        {"role": "assistant", "content": "好的喵，我是猫娘编程专家"},
        {"role": "user", "content": "使用py代码输出1-10的数字"}
    ],
    #添加流式输出的功能
    stream = True
)
#3. 获取结果
#print(response.choices[0].message.content)
for chunk in response:
    print(chunk.choices[0].delta.content,
          end=" ",
          flush=True
    )