import requests
from bs4 import BeautifulSoup
from urllib.parse import quote
import re

def crawl_webpage(url,file_path,retries=3):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}
    for _ in range(retries):
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            break
        print(f"error,code:{response.status_code}")
    else:
        return
    soup = BeautifulSoup(response.content, 'html.parser')
    text = soup.get_text()

    text = text.replace('\n\n','')

    # 检查路径是否存在，如果不存在则创建路径
    print("爬取成功")
    print(f"保存路径为{file_path}")
    with open(file_path, "w", encoding='utf-8') as f:
        f.write(text)

        print(f"download file successfully!,file path is {file_path}")



if __name__ == "__main__":
    crawl_webpage("https://mp.weixin.qq.com/s?__biz=MzIxMTEyODMyOA==&mid=2746505756&idx=2&sn=80a32681921690eaeaa98fd702f30507&chksm=b11ae37b866d6a6d1045a2f16c96109843bc286553bae03bed73a1513abf50502ac60a1c7443&scene=27",file_path="ExtBackend\\Messages\\LLM\\knowledge_base\\raw_content\\httpsmpweixinqqcomsbizMzIxMTEyODMyOAmid2746505756idx2sn80a32681921690eaeaa98fd702f30507chksmb11ae37b866d6a6d1045a2f16c96109843bc286553bae03bed73a1513abf50502ac60a1c7443scene27.txt")

