import requests as rq

import os

from bs4 import BeautifulSoup


def spider(url):
    #UA-伪装
    headers ={
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.89 Safari/537.36 SLBrowser/7.0.0.6251 SLBChan/105'
    }
    res = rq.get(url,headers=headers,timeout=10)
    # res.raise_for_status()    #检查请求
    return res

def writtentofile(text,filepath="C:\\Users\\Lenovo\\Desktop\\modeling\\EduExtension-HIT\\output.txt"):
    with open(filepath,'w',encoding='utf-8') as f:
        f.write(text)

def extract_text_from_html(html):
    # soup = BeautifulSoup(html,'lxml')
    # text = []
    # for tag in soup.body.find_all(True):  #true表示查找所有标签
    #     #去除多余空白符
    #    # 忽略 script 标签  
    #     if tag.name != 'script':  
    #         # 如果标签不是 script，提取其文本内容  
    #         for script_text in tag.find_all(text=True):  
    #             clean_text = ''.join(script_text.strip().split())  
    #             if clean_text:  
    #                 text.append(clean_text)
    # return '\n'.join(text) 
    soup = BeautifulSoup(html, 'lxml')  
    # 查找 body 中的 div 和 p 标签  
    div_and_p_tags = soup.body.find_all(['div', 'p','h'])  
    # 提取这些标签的文本内容  
    text_content = [tag.get_text(strip=True) for tag in div_and_p_tags]  
    # 将所有文本内容合并为一个字符串  
    return '\n'.join(text_content)

if __name__=='__main__':
    url = input("请输入您要恶意的爬取的内容：")
    res = spider(url)
    res_text = res.text
    print(res_text)
    
    page_text = extract_text_from_html(res_text)
    # print(page_text)
    writtentofile(page_text)
    print("写入文件成功")