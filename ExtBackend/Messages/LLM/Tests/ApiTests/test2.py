import os

os.environ["ZHIPUAI_API_KEY"] = "your zhipu api key"
os.environ["TAVILY_API_KEY"] = "your tavily api key"
from langchain_community.chat_models.zhipuai import ChatZhipuAI
from langchain.schema import HumanMessage, SystemMessage

messages = [

    SystemMessage(
        content="You are a smart assistant, please reply to me smartly."
    ),
    HumanMessage(
        content="There were 9 birds on the tree. The hunter shot and killed one. How many birds were there?"
    ),
]

llm = ChatZhipuAI(
    temperature=0.95,
    model="glm-4-flash-250414"
)

llm(messages)
messages = [
    HumanMessage(
        content="类型#裤*风格#英伦*风格#简约"
    ),
]
fine_tuned_model = ChatZhipuAI(
    temperature=0.2, model_name="ft:chatglm3-6b:advertise_gen:sg59pfxk"
)
fine_tuned_model(messages)