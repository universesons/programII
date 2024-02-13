from SparkLLM import Spark

from langchain.chains import SequentialChain,LLMChain,SimpleSequentialChain
from langchain.prompts import PromptTemplate
from langchain.agents import AgentType,initialize_agent,load_tools
from langchain.memory import InMemoryEntityStore,ZepMemory,ChatMessageHistory
# from langchain.embeddings import
# from langchain.cache import
# from langchain.output_parsers import json 

from ExtBackend.Messages.LLM.configs.key_config import *

from typing import Any,Optional,List
import re
import streamlit as st
import json

# import re
import jieba
# import nltk
# from nltk.corpus import stopwords
# from nltk.stem import WordNetLemmatizer
# from nltk.tokenize import word_tokenize
def Verify():
    #验证被选择片段是原片段的一部分
    pass



# 输入数据预处理会丢失数据，丢失现象还比较严重

# def preProcessing_zh(TextMessage):
#     #输入部分预处理，尽可能降低prompt长度
#     keyWords = jieba.analyse.extract_tags(TextMessage,topK = 20,withWeight = False,allowPOS = ())
#     processed_text = " ".join(keyWords)
#     return processed_text



# 现在还没办法做到理解上下文片段


def UnderstandContext():
    #理解上下文片段
    pass


class QustionGenerater: 
    def __init__(self,
                 llm,
                 TextMessage,
                #  ChoiceQuestionTemplate,
                #  AnswerofChoiceQuestionTemplate,
                #  ProgrammingQuestionTemplate,
                #  AnswerofProgrammingQuestionTemplate,
                #  AnswerQuestionTemplate,
                #  AnswerofAnswerQuestionTemplate,
                #  GapFillingQuestionTemplate,
                #  AnswerofGapFillingQuestionTemplate,
                 ) -> None:
        
        self.llm  = llm
        self.TextMessage = TextMessage

        # self.ProgrammingQuestionTemplate = ProgrammingQuestionTemplate
        # self.AnswerofProgrammingQuestionTemplate = AnswerofProgrammingQuestionTemplate
        # self.AnswerQuestionTemplate = AnswerQuestionTemplate
        # self.AnswerofAnswerQuestionTemplate = AnswerofAnswerQuestionTemplate
        # self.GapFillingQuestionTemplate = GapFillingQuestionTemplate
        # self.AnswerofGapFillingQuestionTemplate = AnswerofGapFillingQuestionTemplate


    def GenerateChoiceQuestion(self,TextMessage,ChoiceQuestionTemplate,AnswerofChoiceQuestionTemplate,isFormatedOutput:bool) -> str:
        #生成选择题
        #最简单的，啥技术都别用
        Choice_chain = LLMChain(llm = self.llm,prompt=ChoiceQuestionTemplate)
        Answer_chain = LLMChain(llm = self.llm,prompt=AnswerofChoiceQuestionTemplate)
        ChoiceQuestionAndAnswerChain = SimpleSequentialChain(chains=[Choice_chain,Answer_chain])
        output = ChoiceQuestionAndAnswerChain.run(TextMessage)
        if isFormatedOutput == False:
            return self.llm.dialogue
        else:
            pass
    
    def GenerateAnswerQuestion():
        #生成简答题
        pass

    def GenerateProgrammingQuestion():
        #生成编程题
        pass

    def GenerateGapFillingQuestion(self):
        #生成挖空题
        words = jieba.lcut(self.TextMessage)
        return words

    def VerificationQuestion():
        #验证题目的生成范围
        pass

    def GenerateSolution():
        #生成答案
        pass

    def CountingAndVotes():
        #投票选择
        pass

    def FormatOutput():
        #格式化输出
        pass

#正则表达式做字符串匹配，列表转换为字典
def ListToDict(input_list):
    result_dict = {}
    for item in input_list:
        if '题目' in item[1]:
            title_search = re.search('题目：(.*?)\n选项', item[1], re.DOTALL)
            if title_search:
                result_dict['Title'] = title_search.group(1).strip()
            options_search = re.search('选项：\nA:(.*?)\nB:(.*?)\nC:(.*?)\nD:(.*?)\nend', item[1], re.DOTALL)
            if options_search:
                result_dict['Options'] = {
                    'OptionA': options_search.group(1).strip(),
                    'OptionB': options_search.group(2).strip(),
                    'OptionC': options_search.group(3).strip(),
                    'OptionD': options_search.group(4).strip(),
                }
        elif '答案' in item[1]:
            answer_search = re.search('答案：(.*?)\n解析', item[1], re.DOTALL)
            if answer_search:
                result_dict['Answer'] = answer_search.group(1).strip()
            analysis_search = re.search('解析：(.*?)$', item[1], re.DOTALL)
            if analysis_search:
                result_dict['Analysis'] = analysis_search.group(1).strip()
    return result_dict

def DictToJson(input_dict):
    result_json = json.dumps(input_dict)
    return result_json

if __name__ == "__main__":
    TextMessage = '''LangChain是一个强大的框架，旨在帮助开发人员使用语言模型构建端到端的应用程序。它提供了一套工具、组件和接口，可简化创建由大型语言模型 (LLM) 和聊天模型提供支持的应用程序的过程。LangChain 可以轻松管理与语言模型的交互，将多个组件链接在一起，并集成额外的资源，例如 API 和数据库。'''
#     # ContextMessage = ""
    llm = Spark(temperature = 0.7)
#     ChoiceQuestionTemplate = PromptTemplate(
#             input_variables=["TextMessage"],
#             template='''请生成一道单项选择题,该选择题要包含如下内容的主要知识点:{TextMessage},生成题目的格式如下:以下"(())"内为选择题的模板，其中"x"表示任意字符,"..."表示长度不限
# ((
# 题目:xxx...
# 选项:
# A:xx...,
# B:xx...,
# C:xx...,
# D:xx...,
# end))'''
#         )
#     AnswerofChoiceQuestionTemplate = PromptTemplate(
#             input_variables=["choice_question"],
#             template='''这是一道选择题：{choice_question}请选出这道题目的正确答案,并且给出这道题目正确选项和错误选项的解析,要求给出答案的格式如下:以下"(())"内为答案与解析的模板，其中"x"表示任意字符,"..."表示长度不限
# ((
# 答案:xxx...
# 解析:
# A:xx...,
# B:xx...,
# C:xx...,
# D:xx...,
# end))'''
#         )
    qustion_generater = QustionGenerater(llm=llm,TextMessage=TextMessage)
#     result = qustion_generater.GenerateChoiceQuestion(TextMessage=TextMessage,ChoiceQuestionTemplate=ChoiceQuestionTemplate,AnswerofChoiceQuestionTemplate=AnswerofChoiceQuestionTemplate,isFormatedOutput=False)
#     data = ListToDict(result)
#     st.title(data['Title'])
#     st.header('Options')
#     st.write('A: ', data['Options']['OptionA'])
#     st.write('B: ', data['Options']['OptionB'])
#     st.write('C: ', data['Options']['OptionC'])
#     st.write('D: ', data['Options']['OptionD'])
#     st.header('Answer')
#     st.write(data['Answer'])
#     st.header('Analysis')
#     st.write(data['Analysis'])
    ans = qustion_generater.GenerateGapFillingQuestion()
    print(ans)