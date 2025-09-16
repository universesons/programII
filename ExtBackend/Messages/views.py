import os
import json
from django.shortcuts import get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.utils import timezone
# from .LLM.SparkApi import input_text
from django.views.decorators.csrf import csrf_exempt

from django.core.files.storage import default_storage
from django.core.files.base import ContentFile

from .models import Question, Page,PreInstallQuestion
from .models import HarmfulContentDetection,UserFeedback
from .LLM.embeddings.query_chatglm import query_using_chatglm
from .LLM.embeddings.vectorize_chatglm import vectorize_chatglm

from .LLM.DocumentLoaders.pdfLoader import RapidOCRPDFLoader

from langchain.chains import SimpleSequentialChain
from langchain.llms import chatglm
from langchain.prompts import PromptTemplate
from .LLM.LLM_ChatGLM import *
from .LLM.LLM_Huozi3 import *

from .LLM.DocumentLoaders.imgLoader import RapidOCRLoader

from .reptail.scripts.bilibili_subtitle import get_subtitles_in_range,get_all_subtitles,extract_bv,download_subtitle_file,get_download_url
from .reptail.scripts.download_page_text import crawl_webpage
# from .LLM.configsimport 
from .LLM.LLM_ChatGLM import Chat_with_GLM4_to_instruction

from .LLM.agent.Functions import python_inter,parse_function_call 
from .LLM.harmful_content_detector import check_harmful_content
import hashlib
import asyncio

'''动态构建知识库的难题
首先需要一个数据库查询该页面是否已经被构建过
对于网页来说，url是非常管用的
但是对于本地文件，考虑使用hash作为唯一标识符.
并且每次都需要从前端发送 api_key，而不是保存到后端.
其次，对于浏览器阅读页面和视频浏览页面的处理逻辑，
构建知识库是一致的，
查询语句也差不多，但是可以写成两个函数'''
@csrf_exempt
def post_contents_page_glm(request):
    print("+"*100)
    if request.method == 'POST':
        data = json.loads(request.body)
        url = data.get('url')
        query_sentence = data.get('content')
        qtype = data.get('qType')
        model = data.get('model')

        file_name = del_symbols(url=url)
        file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),  f"LLM\\knowledge_base\\raw_content\\{file_name}.txt")
        index_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),  f"LLM\\knowledge_base\\vector_store\\{file_name}.index")
    '''这个函数就专为浏览器阅读使用'''
    try:
        #先查询
        url_msg = Page.objects.get(url=url)
        print(f"url_msg:{url_msg}")

    except Page.DoesNotExist:        
        # 没找到那就先构建向量数据库
        if(os.path.exists(file_path)):
            print("已经下载过页面但因错误未构建索引和映射文件")
        else:
            print("开始下载...")
            crawl_webpage(url=url,file_path=file_path)
            print("下载成功")
        if(os.path.exists(index_path)):
            print("索引与映射文件构建完毕")
        else:
            vectorize_chatglm(api_key=os.getenv("ZHIPU_KEY"),seperator='',chunk_size=400,chunk_overlap=10,raw_content_name=f"{file_name}.txt",base_name=file_name)
            print("构建完毕")
        # 创建新的Page对象并保存到数据库
        url_msg = Page.objects.create(url=url)
    except Page.MultipleObjectsReturned:
        # 如果找到多个符合条件的实例，会抛出MultipleObjectsReturned异常
        print("Error!MultipleObjectsReturned")
        return
    #如果页面已经记录过但是页面并没有下载过(这里风格转变为if-else形式，交给后期优化的同学)
    if(not os.path.exists(file_path)):
        print("页面已经记录过但是页面并未下载，即将开始下载...")
        crawl_webpage(url=url,file_path=file_path)
        print("下载成功")

        if(os.path.exists(index_path)):
            print("索引与映射文件构建完毕")
        else:
            vectorize_chatglm(api_key=os.getenv("ZHIPU_KEY"),seperator='',chunk_size=400,chunk_overlap=10,raw_content_name=f"{file_name}.txt",base_name=file_name)
            print("构建完毕")
        # 创建新的Page对象并保存到数据库
    matchedList = query_using_chatglm(api_key=os.getenv("ZHIPU_KEY"),base_name=file_name,query_sentence=query_sentence,query_k=2,threshold=2) #base_name怎么确定？
    print("匹配完毕")
    print(matchedList)
    if qtype == 0:
        if model == "glm":
            print("-"*100)
            print(matchedList[0])
            modelResponse = GenerateChoiceQuestion(matchedList[0]) #用0吗？0应该是最匹配的片段
        elif model == "huozi3":
            modelResponse = GenerateChoiceQuestion_huozi3(matchedList[0]) 
    elif qtype ==1:
        if model == "glm":
            modelResponse = GenerateGapFillingQuestion(matchedList[0])
        elif model == "huozi3":
            modelResponse = GenerateGapFillingQuestion_huozi3(matchedList[0]) 
    elif qtype == 2:
        if model == "glm":
            modelResponse = GenerateAnswerQuestion(matchedList[0])
        elif model == "huozi3":
            modelResponse = GenerateAnswerQuestion_huozi3(matchedList[0]) 
        # print(modelResponse)
    elif qtype == 3:
        if model == "glm":
            modelResponse = GenerateProgrammingQuestion(matchedList[0])
        elif model == "huozi3":
            modelResponse = GenerateProgrammingQuestion_huozi3(matchedList[0]) 
    else:
        print("未选择题目类型!")
        exit()
    
    if model == "glm":
        result = format_to_dict_glm(modelResponse=modelResponse)
    elif model == "huozi3":
        result = format_to_dict_huozi3(modelResponse=modelResponse)

    print(f"result:{result}")

    receive_msg = Question(qstem=result['stem'], qtype=qtype,url=url_msg, answer=result['answer'], 
                        analysis=result['analysis'])
    receive_msg.save()
    print("3"*100)
    print(receive_msg.id)

        
    return HttpResponse(json.dumps({"id": receive_msg.id}))


@csrf_exempt
def post_contents_video_glm(request):
    '''这个函数专为bilibilli视频浏览使用'''
    if request.method == 'POST':
        data = json.loads(request.body)
        url = data.get('url')
        start_time = data.get('startTime')
        end_time = data.get('endTime')
        qtype = data.get('qType')
        model = data.get('model')
        print("data:",data)
        bv_number = extract_bv(url)
        file_name = del_symbols(url=url)
        file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),  f"LLM\\knowledge_base\\raw_content\\{file_name}.txt")
        subtitle_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),  f"reptail\\bilibili_subtitle_files\\{bv_number}.json")
        print(f"subtitle_path:{subtitle_path}")
    try:
        url_msg = Page.objects.get(url=url)
        print(f"url_msg:{url_msg}")
    except Page.DoesNotExist:
        # 没找到那就先构建向量数据库,提取字幕信息写为raw_content
        print("视频数据缺失,即将开始构建...")

        SESSDATA = "8e700c13%2C1727954315%2C89ebf%2A41CjDHLaHUJver64KgkVVrhU9a8CbdR4yxP0H6WNoJ7KY3may_D_19maRdSs73rGJLPegSVmlaTjBHVXM5M0tCX2gwVDlaM19XWVA1TG1QSWhpTlZTTnd5akdYVzYyMkp0bFhaRmxsY3A4S3VXOW5vRzNYUkFqOXIzLUxjTXQ0M2xIV2EwbHlLWWhRIIEC"

        subtitle_url = asyncio.run(get_download_url(bv_number=bv_number,sessData=SESSDATA))# 自动化获取SESSDATA
        download_subtitle_file(subtitle_url=subtitle_url,bv_number=bv_number)

        subtitles = get_all_subtitles(subtitle_path)
        with open(file_path,"w",encoding='utf-8') as f:
            f.write(subtitles)

        vectorize_chatglm(api_key=os.getenv("ZHIPU_KEY"),seperator='',chunk_size=400,chunk_overlap=10,raw_content_name=f"{file_name}.txt",base_name=file_name)
        # 创建新的Page对象并保存到数据库
        url_msg = Page.objects.create(url=url)
    except Page.MultipleObjectsReturned:
        # 如果找到多个符合条件的实例，会抛出MultipleObjectsReturned异常
        print("Error!MultipleObjectsReturned")
        return
    print("-"*100)
    print(subtitle_path,start_time,end_time)
    query_sentence = get_subtitles_in_range(subtitle_path,start_time,end_time)
    print("截取片段")
    print(api_key)
    print(file_name)
    print(query_sentence)
    print("+"*100)
    matchedList = query_using_chatglm(api_key=os.getenv("ZHIPU_KEY"),base_name=file_name,query_sentence=query_sentence,query_k=2,threshold=1) #base_name怎么确定？
    if qtype == 0:
        if model == "glm":
            modelResponse = GenerateChoiceQuestion(matchedList[0]) #用0吗？0应该是最匹配的片段
        elif model == "huozi3":
            modelResponse = GenerateChoiceQuestion_huozi3(matchedList[0]) 
    elif qtype ==1:
        if model == "glm":
            modelResponse = GenerateGapFillingQuestion(matchedList[0])
        elif model == "huozi3":
            modelResponse = GenerateGapFillingQuestion_huozi3(matchedList[0]) 
    elif qtype == 2:
        if model == "glm":
            modelResponse = GenerateAnswerQuestion(matchedList[0])
        elif model == "huozi3":
            modelResponse = GenerateAnswerQuestion_huozi3(matchedList[0]) 
        # print(modelResponse)
    elif qtype == 3:
        if model == "glm":
            modelResponse = GenerateProgrammingQuestion(matchedList[0])
        elif model == "huozi3":
            modelResponse = GenerateProgrammingQuestion_huozi3(matchedList[0]) 
    else:
        print("未选择题目类型!")
        exit()
    if model == "glm":
        result = format_to_dict_glm(modelResponse=modelResponse)
        print(result)
    elif model == "huozi3":
        result = format_to_dict_huozi3(modelResponse=modelResponse)
    print("2"*100)
    print("model:",model)
    print(f"result:{result}")

    receive_msg = Question(qstem=result['stem'], qtype=qtype,url=url_msg, answer=result['answer'], 
                        analysis=result['analysis'])
    receive_msg.save()
    return HttpResponse(json.dumps({"id": receive_msg.id}))

@csrf_exempt
def preGenerate_text(request):
    #文本信息预生成题目
    if request.method == 'POST':
        data = json.loads(request.body)
        url = data.get('url')
        query_sentence = data.get('content')
        qtype = data.get('qType')
        model = data.get('model')
        file_name = del_symbols(url=url)
        file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),  f"LLM\\knowledge_base\\raw_content\\{file_name}.txt")
        index_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),  f"LLM\\knowledge_base\\vector_store\\{file_name}.index")
    try:
        #先查询
        url_msg = Page.objects.get(url=url)
        print(f"url_msg:{url_msg}")
    except Page.DoesNotExist:
        # 没找到那就先构建向量数据库
        if(os.path.exists(file_path)):

            print("已经下载过页面但因错误未构建索引和映射文件")
        else:
            print("开始下载...")
            crawl_webpage(url=url,file_path=file_path)
            print("下载成功")
        if(os.path.exists(index_path)):
            print("索引与映射文件构建完毕")
        else:
            vectorize_chatglm(api_key=os.getenv("ZHIPU_KEY"),seperator='',chunk_size=400,chunk_overlap=10,raw_content_name=f"{file_name}.txt",base_name=file_name)
            print("构建完毕")
        # 创建新的Page对象并保存到数据库
        url_msg = Page.objects.create(url=url)
    except Page.MultipleObjectsReturned:
        # 如果找到多个符合条件的实例，会抛出MultipleObjectsReturned异常
        print("Error!MultipleObjectsReturned")
        return

    matchedList = query_using_chatglm(api_key=os.getenv("ZHIPU_KEY"),base_name=file_name,query_sentence=query_sentence,query_k=2,threshold=1) #base_name怎么确定？
    print("匹配完毕")
    if qtype == 0:
        modelResponse = GenerateChoiceQuestion(matchedList[0]) #用0吗？0应该是最匹配的片段
    elif qtype ==1:
        modelResponse = GenerateGapFillingQuestion(matchedList[0])
    elif qtype == 2:
        modelResponse = GenerateAnswerQuestion(matchedList[0])
        print(modelResponse)
    elif qtype == 3:
        modelResponse = GenerateProgrammingQuestion(matchedList[0])
    else:
        print("未选择题目类型!")
        exit()
    
    if model == "glm":
        result = format_to_dict_glm(modelResponse=modelResponse)
    elif model == "huozi3":
        result = format_to_dict_huozi3(modelResponse=modelResponse)
    print(f"result:{result}")
        
    return HttpResponse(json.dumps({'stem':result['stem'],'analysis':result['analysis'],'answer':result['answer']}))

@csrf_exempt
def recordQuestion_text(request):
    #以文本形式生成的题目的保存而已
    data = json.loads(request.body)
    url = data.get('url')
    position = data.get('position')
    qId = data.get('qId')
    position = data.get('position')
    qtype = data.get('qType')
    readMode = data.get('readMode')
    qStem = data.get('qStem')
    qAnswer = data.get('qAnswer')
    qAnalysis = data.get('qAnalysis')

    receive_msg = PreInstallQuestion(url=url,qid=qId,position=position,qtype=qtype,readMode=readMode,qstem=qStem,answer=qAnswer,analysis=qAnalysis)
    receive_msg.save()

    print("保存成功")
    return HttpResponse(json.dumps({'isSaved':True}))
#测试函数一
@csrf_exempt
def q_Test(request):
    id = request.GET.get('id')
    question = get_object_or_404(Question, pk=id)

    return HttpResponse(json.dumps({
                            "stem": question.qstem,
                            "type": question.qtype,
                            "answer": question.answer,
                            "analysis": question.analysis
                        }))
#测试函数二
def q_pre_Test(request):
    id = request.GET.get('id')
    question = get_object_or_404(PreInstallQuestion, pk=id)
    return HttpResponse(json.dumps({
                            "stem": question.qstem,
                            "type": question.qtype,
                            "answer": question.answer,
                            "analysis": question.analysis
                        }))
#目前仅仅是单轮对话加项目简介功能，多轮对话没实现
@csrf_exempt
def chat_with_model_glm4(request):

    data = json.loads(request.body)
    content = data.get('content')
    model = data.get('model')
    # matchedList = query_using_chatglm(api_key=os.getenv("ZHIPU_KEY"),base_name='readme',query_sentence=content,query_k=2,threshold=1.5) 
    # response = Chat_with_GLM4_to_instruction(os.getenv("ZHIPU_KEY"),matchedList[0])
    response = Chat_with_GLM4_to_instruction(os.getenv("ZHIPU_KEY"),content)
    assistantResponse = json.loads(response[0].model_dump_json())['content']
    return HttpResponse(json.dumps({'assistant':assistantResponse}))

#保存url与与之对应的页面题目数量
@csrf_exempt
def record_Url_qNum(request):
    data = json.loads(request.body)
    url = data.get('url')
    qNum = data.get('qNum')

    obj, created = Page.objects.get_or_create(url=url, defaults={'qNum': qNum})

    if not created:
        # 如果对象已经存在，更新qid
        obj.qNum = qNum
        obj.save()

    obj.save()
    print("保存成功！")
    return HttpResponse(json.dumps({'isSaved':True}))

# 检测当前标记的url中有多少题目，若没有则返回-1
@csrf_exempt
def is_Marked_url(request):
    data = json.loads(request.body)
    url = data.get('url')
    try:
        page = Page.objects.get(url=url)
        print(f"page:{page.url}")
        return HttpResponse(json.dumps({"qNum": page.qNum}))
    except Page.DoesNotExist:
        # 如果对象不存在，返回-1
        print("页面不存在！")
        return HttpResponse(json.dumps({"qNum": -1}))

# 根据url和位置获取题目，为了保证是依次往下的，传的时候可以把上次位置传进来，找比上次大的那个
# 在这里使用最蠢的策略，一次把数据全返回前端
@csrf_exempt
def get_Preinstall_Question(request):
    
    url = request.GET.get('url')
    questions = PreInstallQuestion.objects.filter(url=url).order_by('position')
    questions_list = list(questions.values())
    return HttpResponse(json.dumps({"questions":questions_list}))

@csrf_exempt
def getNakedQuestion(request,question_id):
    print(question_id)
    id = question_id
    question = Question.objects.get(id=id)
    return HttpResponse(json.dumps({"stem": question.qstem,
                                    "answer":question.answer,
                                    "analysis":question.analysis}))
@csrf_exempt
def getNakedQuestion_pre(request,question_id):
    print(question_id)
    id = question_id
    question = PreInstallQuestion.objects.get(id=id)
    return HttpResponse(json.dumps({"stem": question.qstem,
                                    "answer":question.answer,
                                    "analysis":question.analysis}))

@csrf_exempt
def getHistoryInPage(request):
    data = json.loads(request.body)
    page = data.get('page')
    pageCap = data.get('pageCap')
    res = []
    questions = Question.objects.order_by('id')
    length = len(questions)
    
    for i in range(page*pageCap, page*pageCap+pageCap):
        if i >= length:
            break
        res.append({
            "id": questions[i].id,
            "type": questions[i].qtype,
            "stem": questions[i].qstem,
        })
    return HttpResponse(json.dumps(res))

@csrf_exempt
def post_img(request):
    if request.method == 'POST':
        img = request.FILES['image']
        
        print(img)
        print(type(img))

        path = default_storage.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),  f"LLM\\knowledge_base\\tmp\\{img.name}") , ContentFile(img.read()))

        loader = RapidOCRLoader(file_path=path)
        docs = loader.load()
        print(docs)
        # elements = loader._get_elements()
        return HttpResponse('Image received')
    else:
        return HttpResponse('Invalid request')
    
#解析py代码并且返回结果
@csrf_exempt
def Interpret_pyCode(request):
    if request.method == 'POST':

        data = json.loads(request.body)
        py_code = data.get('pyCode')
        
        result = python_inter(py_code)
        print(result)
        state = result['state']

        if(state == 'success'):
            output = result['output']
        
        elif(state == 'error'):
            output = result['content']

        else:
            pass
        return HttpResponse(json.dumps({"state":state,"output":output}))
    else:
        return HttpResponse('Invalid request')

#获得user_input后对其进行解析，并考虑一种算法来判断正确情况？
@csrf_exempt
def getUserInput_GLM(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        qStem = data.get('stem')
        user_input = data.get('inputs')
        gold_reference = data.get('goldReference')

        response = evaluate_QuestionAnswer_GLM(qStem=qStem,user_input=user_input,goldReference=gold_reference)
        assistantResponse = json.loads(response[0].model_dump_json())['content']
        
        return HttpResponse(json.dumps({'assistant':assistantResponse}))
    else:
        return HttpResponse('Invalid request')


@csrf_exempt
def user_rating(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        id = data.get('id')
        rate = data.get('rate')
        
        q = Question.objects.get(id = id)
        q.rate = rate
        q.save()

        return HttpResponse('success')
    else:
        return HttpResponse('Invalid request')


@csrf_exempt
def post_contents_page_glm_with_check(request):
    """处理选中文本的新函数，包含有害内容检测"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            selected_text = data.get('selectedText', '')
            url = data.get('url', '')
            
            if not selected_text:
                return JsonResponse({
                    'success': False,
                    'error': '没有选中的文本'
                })
            
            # 首先进行有害内容检测
            harm_detection_result = check_harmful_content(selected_text)
            
            # 保存检测记录到数据库
            detection_record = HarmfulContentDetection.objects.create(
                url=url,
                selected_text=selected_text,
                is_harmful=harm_detection_result['is_harmful'],
                harm_types=harm_detection_result['harm_type'],
                confidence=harm_detection_result['confidence'],
                reasons=harm_detection_result['reasons'],
                suggestions=harm_detection_result['suggestions']
            )
            
            response_data = {
                'success': True,
                'selected_text': selected_text,
                'detection_id': detection_record.id,
                'harm_detection': harm_detection_result
            }
            
            if harm_detection_result['is_harmful']:
                # 如果检测到有害内容，返回警告信息
                response_data.update({
                    'warning': True,
                    'message': '检测到可能的有害或误导信息',
                    'harm_types': harm_detection_result['harm_type'],
                    'suggestions': harm_detection_result['suggestions'],
                    'confidence': harm_detection_result['confidence']
                })
            else:
                # 如果内容安全，继续原有的处理流程
                try:
                    # 调用原有的内容处理逻辑
                    # 您需要根据实际的函数名进行调整
                    response_data.update({
                        'content_safe': True,
                        'message': '内容检测安全，可以正常处理'
                    })
                except Exception as e:
                    response_data.update({
                        'processing_error': True,
                        'error': f'处理内容时出错: {str(e)}'
                    })
            
            return JsonResponse(response_data)
            
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'error': '无效的JSON数据'
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'处理请求时出错: {str(e)}'
            })
    else:
        return JsonResponse({
            'success': False,
            'error': '只支持POST请求'
        })

@csrf_exempt
def check_harmful_text(request):
    """专门用于检测有害内容的API端点"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            text = data.get('text', '')
            url = data.get('url', '')
            
            if not text:
                return JsonResponse({
                    'success': False,
                    'error': '文本不能为空'
                })
            
            result = check_harmful_content(text)
            
            # 保存检测记录
            detection_record = HarmfulContentDetection.objects.create(
                url=url,
                selected_text=text,
                is_harmful=result['is_harmful'],
                harm_types=result['harm_type'],
                confidence=result['confidence'],
                reasons=result['reasons'],
                suggestions=result['suggestions']
            )
            
            return JsonResponse({
                'success': True,
                'detection_id': detection_record.id,
                'result': result
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    else:
        return JsonResponse({
            'success': False,
            'error': '只支持POST请求'
        })

@csrf_exempt
def submit_feedback(request):
    """提交用户反馈"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            detection_id = data.get('detection_id')
            feedback_type = data.get('feedback_type')
            comment = data.get('comment', '')
            
            detection = HarmfulContentDetection.objects.get(id=detection_id)
            
            UserFeedback.objects.create(
                detection=detection,
                feedback_type=feedback_type,
                comment=comment
            )
            
            # 更新检测记录的用户反馈字段
            detection.user_feedback = feedback_type
            detection.save()
            
            return JsonResponse({
                'success': True,
                'message': '反馈提交成功'
            })
            
        except HarmfulContentDetection.DoesNotExist:
            return JsonResponse({
                'success': False,
                'error': '检测记录不存在'
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    else:
        return JsonResponse({
            'success': False,
            'error': '只支持POST请求'
        })

@csrf_exempt
def get_detection_history(request):
    """获取检测历史记录"""
    if request.method == 'GET':
        try:
            url = request.GET.get('url', '')
            page = int(request.GET.get('page', 1))
            page_size = int(request.GET.get('page_size', 10))
            
            queryset = HarmfulContentDetection.objects.all()
            if url:
                queryset = queryset.filter(url__icontains=url)
            
            start = (page - 1) * page_size
            end = start + page_size
            records = queryset[start:end]
            
            data = []
            for record in records:
                data.append({
                    'id': record.id,
                    'url': record.url,
                    'selected_text': record.selected_text[:100] + '...' if len(record.selected_text) > 100 else record.selected_text,
                    'detection_time': record.detection_time.strftime('%Y-%m-%d %H:%M:%S'),
                    'is_harmful': record.is_harmful,
                    'harm_types': record.harm_types,
                    'confidence': record.confidence,
                    'user_feedback': record.user_feedback
                })
            
            return JsonResponse({
                'success': True,
                'data': data,
                'total': queryset.count(),
                'page': page,
                'page_size': page_size
            })
            
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            })
    else:
        return JsonResponse({
            'success': False,
            'error': '只支持GET请求'
        })

#计算文件的hash作为唯一标识符
def calculate_file_hash(file_path):
    with open(file_path, 'rb') as f:
        file_data = f.read()
        file_hash = hashlib.sha256(file_data).hexdigest()
    return file_hash

def del_symbols(url):
    file_name = re.sub(r'[^a-zA-Z0-9]', '', url)
    return file_name

if __name__ == "__main__":
    subtitle_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),  f"reptail\\bilibili_subtitle_files\\???.json")
    print(subtitle_path)