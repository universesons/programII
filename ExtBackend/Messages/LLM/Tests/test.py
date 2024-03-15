from SparkLLM import Spark

from langchain.chains import SequentialChain,LLMChain,SimpleSequentialChain,ConversationChain
from langchain.prompts import PromptTemplate
from langchain.agents import AgentType,initialize_agent,load_tools
from langchain.memory import ConversationSummaryBufferMemory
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
from django import template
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
    #理解上下文片段,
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
        self.buffer_memory = ConversationSummaryBufferMemory(llm=llm,max_token_limit=1024) 

        # self.ProgrammingQuestionTemplate = ProgrammingQuestionTemplate
        # self.AnswerofProgrammingQuestionTemplate = AnswerofProgrammingQuestionTemplate
        # self.AnswerQuestionTemplate = AnswerQuestionTemplate
        # self.AnswerofAnswerQuestionTemplate = AnswerofAnswerQuestionTemplate
        # self.GapFillingQuestionTemplate = GapFillingQuestionTemplate
        # self.AnswerofGapFillingQuestionTemplate = AnswerofGapFillingQuestionTemplate


    def GenerateChoiceQuestion(self,TextMessage,ChoiceQuestionTemplate,AnswerofChoiceQuestionTemplate) -> str:
        #生成选择题
        #最简单的，啥技术都别用
        Choice_chain = ConversationChain(llm = self.llm,prompt=ChoiceQuestionTemplate,memory=self.buffer_memory,verbose=True)
        Answer_chain = ConversationChain(llm = self.llm,prompt=AnswerofChoiceQuestionTemplate,memory=self.buffer_memory,verbose=True)
        ChoiceQuestionAndAnswerChain = SimpleSequentialChain(chains=[Choice_chain,Answer_chain])
        ChoiceQuestionAndAnswerChain.invoke(TextMessage)
        return self.llm.dialogue
    
    def GenerateAnswerQuestion(self,TextMessage,AnswerQuestionTemplate,AnswerofAnswerQuestionTemplate)->str:
        #生成简答题
        memory = ConversationSummaryBufferMemory(memory_key="history",max_token_limit=1024)
        AnswerQuestion_chain = LLMChain(llm = self.llm,prompt=AnswerQuestionTemplate,verbose=True,memory=memory)
        Answerofanswerquestion_chain = LLMChain(llm = self.llm,prompt=AnswerofAnswerQuestionTemplate)
        AnswerQuestionAndAnswerChain = SimpleSequentialChain(chains=[AnswerQuestion_chain,Answerofanswerquestion_chain])
        AnswerQuestionAndAnswerChain.invoke(TextMessage)
        return self.llm.dialogue,memory.load_memory_variables({})
    def GenerateProgrammingQuestion(self,TextMessage,ProgrammingQuestionTemplate,AnswerofProgrammingQuestionTemplate)->str:
        #生成编程题
        Programming_chain = LLMChain(llm = self.llm,prompt=ProgrammingQuestionTemplate)
        Answer_chain = LLMChain(llm = self.llm,prompt=AnswerofProgrammingQuestionTemplate)
        ProgrammingQuestionAndAnswerChain = SimpleSequentialChain(chains=[Programming_chain,Answer_chain])
        ProgrammingQuestionAndAnswerChain.invoke(TextMessage)
        return self.llm.dialogue

    def GenerateGapFillingQuestion(self,TextMessage,GapFillingQuestionTemplate,AnswerofGapFillingQuestionTemplate)->str:
        #生成挖空题
        GapFilling_chain = LLMChain(llm = self.llm, prompt=GapFillingQuestionTemplate)
        Answer_chain = LLMChain(llm = self.llm, prompt=AnswerofGapFillingQuestionTemplate)
        GapFillingQuestionAndAnswerChain = SimpleSequentialChain(chains=[GapFilling_chain, Answer_chain])
        GapFillingQuestionAndAnswerChain.invoke(TextMessage)
        return self.llm.dialogue

    def VerificationQuestion():
        #验证题目的生成范围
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
    
    TextMessage = '''截至2019年10月，太阳系包括太阳、8个行星、近500个卫星和至少120万个小行星。还有一些矮行星和彗星。'''
#     # ContextMessage = ""
    llm = Spark(temperature = 0.5)
    #摘要缓存记忆
    # buffer_memory = ConversationSummaryBufferMemory(llm=llm,max_token_limit=1024) 
    ChoiceQuestionTemplate = PromptTemplate(
            input_variables=["TextMessage"],
            template='''请生成一道单项选择题,该选择题要包含如下内容的主要知识点:{TextMessage},生成题目的格式如下:以下"(())"内为选择题的模板，其中"x"表示任意字符,"..."表示长度不限
((
题目:xxx...
选项:
A:xx...,
B:xx...,
C:xx...,
D:xx...,
end))'''
        )
    AnswerofChoiceQuestionTemplate = PromptTemplate(
            input_variables=["choice_question"],
            template='''这是一道选择题：{choice_question}请选出这道题目的正确答案,并且给出这道题目正确选项和错误选项的解析,要求给出答案的格式如下:以下"(())"内为答案与解析的模板，其中"x"表示任意字符,"..."表示长度不限
((
答案:xxx...
解析:
A:xx...,
B:xx...,
C:xx...,
D:xx...,
end))'''
        )
    ProgrammingQuestionTemplate=PromptTemplate(
            input_variables=["TextMessage"],
            template='''请生成一道编程题,该编程题目应当依据如下内容出题{TextMessage},生成题目的格式如下:以下"(())"内为编程题的模板，其中"x"表示任意字符,"..."表示长度不限
            ((
                题目:xxx...
            ))
            '''
    )
    AnswerofProgrammingQuestionTemplate=PromptTemplate(
          input_variables=["programme_question"],
            template='''这是一道编程题目：{programme_question},默认使用c语言给出答案(可执行代码)并对答案做解析。最终答案格式按照(())给出，其中"x"表示任意字符,"..."表示长度不限
            ((
               答案：xxx...
               解析：xxx...
            ))
            '''
    )
    AnswerQuestionTemplate=PromptTemplate(
        input_variables=["TextMessage"],
        template='''依据聊天记录{history}，请生成一道简答题,该简答题目应当依据如下内容出题{TextMessage},生成题目的格式如下:以下"(())"内为编程题的模板，其中"x"表示任意字符,"..."表示长度不限
            ((
                题目：xxx...
            ))'''
    )
    AnswerofAnswerQuestionTemplate=PromptTemplate(
        input_variables=["answer_question"],
        template='''这是一道简答题：{answer_question}请答出这道题目的正确答案,并给出解析，答最终答案格式按照(())给出，其中"x"表示任意字符,"..."表示长度不限
        ((
            答案：xxx...
            解析：xxx...
        ))'''
    )
    GapFillingQuestionTemplate=PromptTemplate(
        input_variables=["TextMessage"],
        template='''请生成一道填空题,该挖空题目应当依据如下内容出题{TextMessage}
        出题可以按照以下格式出题，例如：
        当TextMessage是"截至2019年10月，太阳系包括太阳、8个行星、近500个卫星和至少120万个小行星。还有一些矮行星和彗星。"
        可以出题为：太阳系包括___个行星。
        你应当先对给出内容进行提炼，之后生成填空题，生成题目的内容应当依照{TextMessage}而定，不许按照举例内容出题，生成题目的格式如下:以下"(())"内为编程题的模板，其中"x"表示任意字符,"..."表示长度不限，"____"表示所需要填空的内容
            ((
                题目：xxx...____...
            ))'''
    )
    AnswerofGapFillingQuestionTemplate=PromptTemplate(
        input_variables=["gap_filling_question"],
        template='''这是一道填空题：{gap_filling_question}请答出这道题目的正确答案,并给出解析，答最终答案格式按照(())给出，其中"x"表示任意字符,"..."表示长度不限
        ((
            答案：xxx...____...
            解析：xxx...
        ))'''
    )
    qustion_generater = QustionGenerater(llm=llm,TextMessage=TextMessage)
    #选择题
    # result1 = qustion_generater.GenerateChoiceQuestion(TextMessage=TextMessage,ChoiceQuestionTemplate=ChoiceQuestionTemplate,AnswerofChoiceQuestionTemplate=AnswerofChoiceQuestionTemplate)
    #编程题
#    result2=qustion_generater.GenerateProgrammingQuestion(TextMessage=TextMessage,ProgrammingQuestionTemplate=ProgrammingQuestionTemplate,AnswerofProgrammingQuestionTemplate=AnswerofProgrammingQuestionTemplate)
    #简答题
    result3=qustion_generater.GenerateAnswerQuestion(TextMessage=TextMessage,AnswerQuestionTemplate=AnswerQuestionTemplate,AnswerofAnswerQuestionTemplate=AnswerofAnswerQuestionTemplate)
    #填空题
    # result4=qustion_generater.GenerateGapFillingQuestion(TextMessage=TextMessage, GapFillingQuestionTemplate=GapFillingQuestionTemplate, AnswerofGapFillingQuestionTemplate=AnswerofGapFillingQuestionTemplate)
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
#     ans = qustion_generater.GenerateGapFillingQuestion()
    
    print(result3)