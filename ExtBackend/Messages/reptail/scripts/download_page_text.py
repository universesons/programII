import requests
from bs4 import BeautifulSoup
from urllib.parse import quote
import re

def crawl_webpage(url, retries=3):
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

    file_name = del_symbols(url)
    with open(f"ExtBackend\\Messages\\LLM\\knowledge_base\\raw_content\\{file_name}.txt", "w",encoding='utf-8') as f:
        f.write(text)

def del_symbols(url):
    file_name = re.sub(r'\W+', '', url)
    return file_name


