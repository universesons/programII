import asyncio
from bilibili_api import video, Credential
from bilibili_api.video import Video
import traceback
import requests
from config import SESSDATA
# 你的 sessdata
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

async def get_download_url(bv_number:str,sessData:str) -> str:
    bv_number = bv_number
    subtitle_info = await get_subtitle_for_bv(bv_number,sessData)
    if subtitle_info:
        # print("字幕信息:", subtitle_info)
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
    # 发送 GET 请求
    try:
        response = requests.get(subtitle_url)
        response.raise_for_status()

        with open(f'ExtBackend\\Messages\\reptail\\bilibili_subtitle_files\\{bv_number}.json', 'wb') as f:
            f.write(response.content)
        print("success!")
    except:
        traceback.print_exc()


if __name__ == "__main__":
    url = asyncio.run(get_download_url(bv_number="BV1Jb411U7u2",sessData=SESSDATA))
    download_subtitle_file(url,"BV1Jb411U7u2")

