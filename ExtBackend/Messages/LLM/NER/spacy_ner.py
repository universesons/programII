import spacy
import os
from spacy.lang.zh import Chinese

nlp = spacy.load('zh_core_web_md')

stopwords = nlp.Defaults.stop_words

file_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),f'knowledge_base\\raw_content')

words = []

# words_set = {}

for filename in os.listdir(file_path):
    # print(filename)
    #首先是把所有名词提取出来
    if filename.endswith(".txt"):
        with open(os.path.join(file_path, filename), 'r',encoding='utf-8') as file:
            text = file.read()
            doc = nlp(text)
            #简单分词后去除停用词
            for word in doc:
                if word.text not in stopwords:
                    # words为所有名词的列表，但是存在大量重复
                    words.append(word.text)
            words = list(set(words))
            doc = ' '.join(words)
            with open ("123.txt","w",encoding='utf-8') as f:
                f.write(doc)
            # break
            # doc = nlp(' '.join(words))
            # print(doc.ents)
            # print(words_set)
            # break
            # print(f'File: {filename}')
            #使用命名实体识别效果很差
            # for ent in doc.ents:
            #     print(ent.text, ent.label_)
            # break
            # print('\n')



# nlp = spacy.load('zh_core_web_md')
# print(nlp)
# print("+"*100)