##启动脚本
import subprocess
import os
# 定义要执行的命令
command_selection = "python optimize_instructions.py --optimizer=\"glm-4\" --scorer=\"glm-4\" --instruction_pos=\"Q_begin\" --dataset=\"question\" --task=\"selections\" --glm-4_api_key=\"610fa972690b79f26e33d5f4d1d37ecf.6C8i6HUc5YdCWEuB\""
command_programming = "python optimize_instructions.py --optimizer=\"glm-4\" --scorer=\"glm-4\" --instruction_pos=\"Q_begin\" --dataset=\"question\" --task=\"programming\" --glm-4_api_key=\"610fa972690b79f26e33d5f4d1d37ecf.6C8i6HUc5YdCWEuB\""
command_answer = "python optimize_instructions.py --optimizer=\"glm-4\" --scorer=\"glm-4\" --instruction_pos=\"Q_begin\" --dataset=\"question\" --task=\"answer\" --glm-4_api_key=\"610fa972690b79f26e33d5f4d1d37ecf.6C8i6HUc5YdCWEuB\""
command_gap_filling = "python optimize_instructions.py --optimizer=\"glm-4\" --scorer=\"glm-4\" --instruction_pos=\"Q_begin\" --dataset=\"question\" --task=\"gap_filling\" --glm-4_api_key=\"610fa972690b79f26e33d5f4d1d37ecf.6C8i6HUc5YdCWEuB\""

# 使用subprocess模块执行命令,注意根据用户选择更改题型，暂留接口
current_path = os.path.abspath(__file__)
relative_path1=os.path.join('..','optimization')
target_directory=os.path.join(current_path,relative_path1)
print(target_directory)
os.chdir(target_directory)
print("opro已经成功启动，请等待")
subprocess.run(command_selection, shell=True, check=True)  
##输出最终答案,返回最终不同提示内容
import csv
# 指定CSV文件的路径
csv_file_path = 'E:\\COLLEGE\\EduExtension_GLM\\opro-main\\outputs\\optimization-results\\QUESTION-selections-s-glm-4-o-glm-4-2024-04-03-18-43-07\\result_by_instruction\\cffe6d6f4a4396288ad89371346820fd.csv'  # 请将此路径替换为你的CSV文件的实际路径
# 初始化一个字典来存储提取的数据
extracted_data = {}
# 使用with语句打开CSV文件，确保文件在读取后会被正确关闭
with open(csv_file_path, mode='r', encoding='utf-8') as csvfile:
    # 创建一个CSV阅读器
    reader = csv.DictReader(csvfile)
    result=list(reader)
    #print(result[-1])
    text=result[-1]['raw_prompt']
    parts = text.split('\n', 1)
    prompt=parts[0]
    content=parts[1]
    examples=result[-1]['parsed_answer']+result[-1]["raw_answer"]
    final_prompt="示例样本：\n"+content+examples+"\n"+"指令："+prompt
    