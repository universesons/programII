import asyncio
from bilibili_api import video, Credential
from bilibili_api.video import Video
import traceback
import requests
import re
import os
from selenium import webdriver
import time
import json
# from selenium import webdriver
# from configs.config import SESSDATA
SESSDATA = "8e700c13%2C1727954315%2C89ebf%2A41CjDHLaHUJver64KgkVVrhU9a8CbdR4yxP0H6WNoJ7KY3may_D_19maRdSs73rGJLPegSVmlaTjBHVXM5M0tCX2gwVDlaM19XWVA1TG1QSWhpTlZTTnd5akdYVzYyMkp0bFhaRmxsY3A4S3VXOW5vRzNYUkFqOXIzLUxjTXQ0M2xIV2EwbHlLWWhRIIEC"
import json

async def get_subtitle_for_bv(bv_number:str,sessData:str) -> dict:
    try:
        # 创建 Credential 对象
        credential = Credential(sessData)
        # 创建视频对象，传入 Credential 对象
        video = Video(bvid=bv_number, credential=credential)
        # print("+"*100)
        video_info = await video.get_info()  # 获取视频信息
        # print("+"*100)
        cid = video_info["cid"]  # 获取视频cid
        # print("+"*100)
        subtitle_info = await video.get_subtitle(cid=cid)  # 获取字幕信息
        # print("+"*100)
        return subtitle_info
    except Exception as e:
        print(f"获取字幕时出现错误: {e}")
        traceback.print_exc()  # 打印详细的错误信息
'''获取字幕下载链接'''
async def get_download_url(bv_number:str,sessData:str) -> str:
    bv_number = bv_number
    subtitle_info = await get_subtitle_for_bv(bv_number,sessData)
    if subtitle_info:
        print("字幕信息:", subtitle_info)
        subtitles = subtitle_info['subtitles']
        for subtitle in subtitles:
            # 打印字幕的 URL
            print(subtitle['subtitle_url'])
            download_url = subtitle['subtitle_url']
            return download_url
    else:
        print("未找到字幕信息。")

def download_subtitle_file(subtitle_url:str,bv_number:str):
    # 字幕的 URL
    subtitle_url = f"https:{subtitle_url}"
    print(f"请求地址为:{subtitle_url}")
    # 发送 GET 请求
    try:
        response = requests.get(subtitle_url)
        response.raise_for_status()
        file_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),f'bilibili_subtitle_files\\{bv_number}.json')
        with open(file_path, 'wb') as f:
            f.write(response.content)
        print("视频信息提取成功！")
    except:
        traceback.print_exc()
        print("请求失败！请检查该视频是否存在字幕或SESSDATA是否过期")
        exit()

'''获取指定范围内的字幕并连接为字符串'''
def get_subtitles_in_range(subtitle_file_path:str, start_time:str, end_time:str) -> str:

    subtitles = ""
    with open(subtitle_file_path,"rb") as f:
        subtitle_file = f.read()

    subtitle_file =json.loads(subtitle_file)

    for subtitle in subtitle_file["body"]:
        # print("+"*100)
        if subtitle["from"] >= start_time and subtitle["to"] <= end_time:
            subtitles += subtitle["content"] + " "

    return subtitles

'''获取全部字幕并链接为字符串'''
def get_all_subtitles(subtitle_file_path:str) ->str:
    subtitles = ""
    
    with open(subtitle_file_path,"rb") as f:
        subtitle_file = f.read()

    subtitle_file =json.loads(subtitle_file)

    for subtitle in subtitle_file["body"]:
            subtitles += subtitle["content"] + " "

    return subtitles

def extract_bv(url:str):
    pattern = r"https://www\.bilibili\.com/video/(BV[\w]+)/"
    bv_number = re.match(pattern,url)
    return bv_number.group(1) 

def bilibili_cookie():
    web = webdriver.Chrome()
    web.get('https://www.bilibili.com')
    dictcookies = web.get_cookies()  
    jsoncookies = json.dumps(dictcookies) 
    print(jsoncookies)
    return jsoncookies
if __name__ == "__main__":
    # url = asyncio.run(get_download_url(bv_number="BV15y421a78c",sessData=SESSDATA))
    # download_subtitle_file(url,"BV15y421a78c")
    # ans = get_all_subtitles("D:\\myFirstExtension\\EduExtension-HIT\\ExtBackend\\Messages\\reptail\\bilibili_subtitle_files\\BV1Jb411U7u2.json")
    # print(ans)
    # ans = extract_bv("https://www.bilibili.com/video/BV1XV411Q7Qv/?spm_id_from=333.1007.tianma.1-2-2.click")
    # print(ans)
    # print(extract_bv())
    ans = bilibili_cookie()
    