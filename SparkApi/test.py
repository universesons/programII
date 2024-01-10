import SparkApi
#以下密钥信息从控制台获取
appid = "6f2c8915"     #填写控制台中获取的 APPID 信息
api_secret = "ZWE5NTJlNDZjMWU2MzY3NzVkMzE5Njc0"   #填写控制台中获取的 APISecret 信息
api_key ="74ce91032c79517d3184f045857431e2"    #填写控制台中获取的 APIKey 信息


domain = "generalv3"
Spark_url = "ws://spark-api.xf-yun.com/v3.1/chat"

text =[]

# length = 0

def getText(role,content):
    jsoncon = {}
    jsoncon["role"] = role
    jsoncon["content"] = content
    text.append(jsoncon)
    return text

def getlength(text):
    length = 0
    for content in text:
        temp = content["content"]
        leng = len(temp)
        length += leng
    return length

def checklen(text):
    while (getlength(text) > 8000):
        del text[0]
    return text
    


if __name__ == '__main__':
    text.clear
    while(1):
        Input = input("\n" +"我:")
        question = checklen(getText("user",Input))
        SparkApi.answer =""
        print("星火:",end = "")
        SparkApi.main(appid,api_key,api_secret,Spark_url,domain,question)
        getText("assistant",SparkApi.answer)
        # print(str(text))

