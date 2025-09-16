# Copyright 2023 The OPRO Authors
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""The utility functions for prompting GPT and Google Cloud models."""

import time
import jwt
import google.generativeai as palm
import openai
from zhipuai import ZhipuAI,ZhipuAIError
import logging


def call_openai_server_single_prompt(
    prompt, model="gpt-3.5-turbo", max_decode_steps=20, temperature=0.8
):
  """The function to call OpenAI server with an input string."""
  try:
    completion = openai.ChatCompletion.create(
        model=model,
        temperature=temperature,
        max_tokens=max_decode_steps,
        messages=[
            {"role": "user", "content": prompt},
        ],
    )
    return completion.choices[0].message.content

  except openai.error.Timeout as e:
    retry_time = e.retry_after if hasattr(e, "retry_after") else 30
    print(f"Timeout error occurred. Retrying in {retry_time} seconds...")
    time.sleep(retry_time)
    return call_openai_server_single_prompt(
        prompt, max_decode_steps=max_decode_steps, temperature=temperature
    )

  except openai.error.RateLimitError as e:
    retry_time = e.retry_after if hasattr(e, "retry_after") else 30
    print(f"Rate limit exceeded. Retrying in {retry_time} seconds...")
    time.sleep(retry_time)
    return call_openai_server_single_prompt(
        prompt, max_decode_steps=max_decode_steps, temperature=temperature
    )

  except openai.error.APIError as e:
    retry_time = e.retry_after if hasattr(e, "retry_after") else 30
    print(f"API error occurred. Retrying in {retry_time} seconds...")
    time.sleep(retry_time)
    return call_openai_server_single_prompt(
        prompt, max_decode_steps=max_decode_steps, temperature=temperature
    )

  except openai.error.APIConnectionError as e:
    retry_time = e.retry_after if hasattr(e, "retry_after") else 30
    print(f"API connection error occurred. Retrying in {retry_time} seconds...")
    time.sleep(retry_time)
    return call_openai_server_single_prompt(
        prompt, max_decode_steps=max_decode_steps, temperature=temperature
    )

  except openai.error.ServiceUnavailableError as e:
    retry_time = e.retry_after if hasattr(e, "retry_after") else 30
    print(f"Service unavailable. Retrying in {retry_time} seconds...")
    time.sleep(retry_time)
    return call_openai_server_single_prompt(
        prompt, max_decode_steps=max_decode_steps, temperature=temperature
    )

  except OSError as e:
    retry_time = 5  # Adjust the retry time as needed
    print(
        f"Connection error occurred: {e}. Retrying in {retry_time} seconds..."
    )
    time.sleep(retry_time)
    return call_openai_server_single_prompt(
        prompt, max_decode_steps=max_decode_steps, temperature=temperature
    )


def call_openai_server_func(
    inputs, model="gpt-3.5-turbo", max_decode_steps=20, temperature=0.8
):
  """The function to call OpenAI server with a list of input strings."""
  if isinstance(inputs, str):
    inputs = [inputs]
  outputs = []
  for input_str in inputs:
    output = call_openai_server_single_prompt(
        input_str,
        model=model,
        max_decode_steps=max_decode_steps,
        temperature=temperature,
    )
    outputs.append(output)
  return outputs


def call_palm_server_from_cloud(
    input_text, model="text-bison-001", max_decode_steps=20, temperature=0.8
):
  """Calling the text-bison model from Cloud API."""
  assert isinstance(input_text, str)
  assert model == "text-bison-001"
  all_model_names = [
      m
      for m in palm.list_models()
      if "generateText" in m.supported_generation_methods
  ]
  model_name = all_model_names[0].name
  try:
    completion = palm.generate_text(
        model=model_name,
        prompt=input_text,
        temperature=temperature,
        max_output_tokens=max_decode_steps,
    )
    output_text = completion.result
    return [output_text]
  except:  # pylint: disable=bare-except
    retry_time = 10  # Adjust the retry time as needed
    print(f"Retrying in {retry_time} seconds...")
    time.sleep(retry_time)
    return call_palm_server_from_cloud(
        input_text, max_decode_steps=max_decode_steps, temperature=temperature
    )
#调用chatglm4作为提示工程优化
def generate_token(apikey:str,exp_seconds:int):
  try:
    id,secret=apikey.split(".")
  except Exception as e:
    raise Exception(f"Invalid apikey:{apikey}")
  payload={
    "api_key":id,
    "exp":int(round(time.time()*1000))+exp_seconds*1000,
    "timestamp":int(round(time.time()*1000)),
  }
  return jwt.encode(
    payload,
    secret,
    algorithm="HS256",
    headers={"alg":"HS256","sign_type":"SIGN"}
  )
# def call_chatglm4(input_text,model="glm-4-flash-250414",max_decode_steps=50,temperature=0.8):
#     apikey="f5520224a77d7d1df6c1bb6e6b0485f1.wj1qDYZ8tdeSQUfb"
#     exp_seconds=100000
#     tokens=generate_token(apikey,exp_seconds)
#     url="https://open.bigmodel.cn/api/paas/v4/chat/completions"
#     inputs=[input_text]
#     outputs=[]
#     for inputs_str in inputs:  
#       data={
#         "prompt":[
#           {
#             "role":"user",
#             "content":inputs_str,
#           }
#         ],
#         "model":model,
#         "max_tokens":max_decode_steps,
#         "temperature":temperature,
#         "stream":False,
#       }
#       response=requests.post(url,headers={"Authorization":f"Bearer {tokens}"},json=data)
#       print(response.json())
#       print("++++")
#       outputs.append(response.json().choice[0].message.content)
#     print("calling sucess")
    
def call_chatglm4(
  input_text, model="glm-4-flash-250414",max_decode_steps=50,temperature=0.8
):
  "调用智谱ai"
  client=ZhipuAI(api_key="610fa972690b79f26e33d5f4d1d37ecf.6C8i6HUc5YdCWEuB")
  if isinstance(input_text,str):
    inputs = [input_text]
  outputs=[]
  #print(temperature)
  i=0
  for input_str in inputs:
    #print(input_str)
    #print(i)
    i+=1
    try:
      response=client.chat.completions.create(
        messages=[{
                "role":"user",
                "content":input_str
          }],
        model=model,
        max_tokens=max_decode_steps,
        temperature=temperature,
        stream=False,
      )
    except ZhipuAIError as e:
      logging.info(f"Error ocurred:{e}")
    print(response.choices[0].message.content)
    outputs.append(response.choices[0].message.content)
    return outputs