##启动脚本
import subprocess
import os
from datetime import datetime
import csv
# 定义要执行的命令
command_selection = "python optimize_instructions.py --optimizer=\"glm-4\" --scorer=\"glm-4\" --instruction_pos=\"Q_begin\" --dataset=\"question\" --task=\"selections\" --glm-4_api_key=\"610fa972690b79f26e33d5f4d1d37ecf.6C8i6HUc5YdCWEuB\""
command_programming = "python optimize_instructions.py --optimizer=\"glm-4\" --scorer=\"glm-4\" --instruction_pos=\"Q_begin\" --dataset=\"question\" --task=\"programming\" --glm-4_api_key=\"610fa972690b79f26e33d5f4d1d37ecf.6C8i6HUc5YdCWEuB\""
command_answer = "python optimize_instructions.py --optimizer=\"glm-4\" --scorer=\"glm-4\" --instruction_pos=\"Q_begin\" --dataset=\"question\" --task=\"answer\" --glm-4_api_key=\"610fa972690b79f26e33d5f4d1d37ecf.6C8i6HUc5YdCWEuB\""
command_gap_filling = "python optimize_instructions.py --optimizer=\"glm-4\" --scorer=\"glm-4\" --instruction_pos=\"Q_begin\" --dataset=\"question\" --task=\"gap_filling\" --glm-4_api_key=\"610fa972690b79f26e33d5f4d1d37ecf.6C8i6HUc5YdCWEuB\""
def find_last_directory(path):
    # 列出路径下的所有文件夹和文件
    entries = os.listdir(path)  
    # 过滤出所有文件夹
    directories = [entry for entry in entries if os.path.isdir(os.path.join(path, entry))]   
    # 如果没有文件夹，返回None
    if not directories:
        return None 
    # 找出最新的文件夹（根据文件夹的修改时间）
    last_directory = max(directories, key=lambda d: os.path.getmtime(os.path.join(path, d)))
    return last_directory
def find_latest_csv_filename(folder_path):
    # 初始化一个变量来存储最新的CSV文件名
    latest_csv_filename = None
    # 初始化一个变量来存储最新的文件修改时间
    latest_mod_time = datetime.min

    # 遍历文件夹中的所有文件
    for filename in os.listdir(folder_path):
        # 检查文件是否以.csv结尾，并且是一个文件而不是文件夹
        if filename.endswith('.csv') and os.path.isfile(os.path.join(folder_path, filename)):
            # 获取文件的修改时间
            mod_time = datetime.fromtimestamp(os.path.getmtime(os.path.join(folder_path, filename)))
            # 如果这个文件的修改时间比之前记录的最新时间还要新，更新记录
            if mod_time > latest_mod_time:
                latest_mod_time = mod_time
                latest_csv_filename = filename
    return latest_csv_filename
def find_folder_with_selections(parent_dir):
    # 递归函数，用于搜索包含"selections"的文件夹
    def search_folders(directory):
        for entry in os.listdir(directory):
            full_entry_path = os.path.join(directory, entry)
            # 如果当前条目是文件夹，检查它是否包含"selections"
            if os.path.isdir(full_entry_path) and "selections" in entry:
                return full_entry_path  # 返回找到的第一个匹配的文件夹路径
            # 如果当前条目是文件夹，递归搜索它的子文件夹
            elif os.path.isdir(full_entry_path):
                result = search_folders(full_entry_path)
                if result:  # 如果在子文件夹中找到了匹配的文件夹，返回结果
                    return result
        return None  # 如果没有找到匹配的文件夹，返回None

    # 从父目录开始搜索
    return search_folders(parent_dir)
def gen_prompt(csv_file_path):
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
    return final_prompt
     
def run():
# 使用subprocess模块执行命令,注意根据用户选择更改题型，暂留接口
    current_path = os.path.abspath(__file__)
    relative_path1=os.path.join('..','optimization')
    relative_path2=os.path.join('..','..','outputs','optimization-results')
    target_directory=os.path.join(current_path,relative_path1)
    # print("===========================")
    # print(target_directory)
    os.chdir(target_directory)
    print("opro已经成功启动，请等待")
    subprocess.run(command_selection, shell=True, check=True)  
    ##输出最终答案,返回最终不同提示内容
    # 指定CSV文件的路径
    output_directory=os.path.join(current_path,relative_path2)
    csv_floders_directory=find_last_directory(output_directory)
    csv_directory=os.path.join(output_directory,csv_floders_directory,'result_by_instruction')
    last_csv_directory=find_latest_csv_filename(csv_directory)
    csv_file_path=os.path.join(csv_directory, last_csv_directory)
    #csv_file_path = 'E:\\COLLEGE\\EduExtension_GLM\\opro-main\\outputs\\optimization-results\\QUESTION-selections-s-glm-4-o-glm-4-2024-04-03-18-43-07\\result_by_instruction\\cffe6d6f4a4396288ad89371346820fd.csv' 
    return gen_prompt(csv_file_path)
def main():
    current_path = os.path.abspath(__file__)
    print("+++++++++")
    relative_path2=os.path.join('..','..','outputs','optimization-results')
    output_directory=os.path.join(current_path,relative_path2)
    selections_directory=find_folder_with_selections(output_directory)
    ##如果有selections
    if selections_directory:
        csv_file_folder_path=os.path.join(selections_directory, 'result_by_instruction')
        last_csv_directory=find_latest_csv_filename(csv_file_folder_path)
        csv_file_path=os.path.join(csv_file_folder_path, last_csv_directory)
        return gen_prompt(csv_file_path)
    else:
    ##如果没有在run()生成
        return run()