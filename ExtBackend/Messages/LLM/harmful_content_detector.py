import json
import requests
from typing import Dict, List, Tuple

class HarmfulContentDetector:
    """有害内容检测器"""
    
    def __init__(self):
        self.harmful_keywords = [
            # 暴力相关
            "暴力", "杀害", "伤害", "攻击", "恐怖主义", "威胁", "殴打",
            # 仇恨言论
            "歧视", "种族主义", "性别歧视", "仇恨", "偏见", "排斥",
            # 误导信息
            "假新闻", "虚假信息", "谣言", "欺骗", "造假", "误导",
            # 不当内容
            "色情", "赌博", "毒品", "自残", "自杀", "违法"
        ]
        
        self.misinformation_indicators = [
            "据未证实消息", "某些人说", "据传", "有人声称",
            "绝对", "100%", "永远", "从不", "所有人都",
            "秘密消息", "内部消息", "可靠消息称"
        ]
    
    def detect_harmful_content(self, text: str) -> Dict:
        """
        检测文本中的有害内容
        
        参数:
        text (str): 要检测的文本
        
        返回:
        Dict: 包含检测结果的字典
        """
        result = {
            "is_harmful": False,
            "harm_type": [],
            "confidence": 0.0,
            "reasons": [],
            "suggestions": []
        }
        
        # 关键词检测
        harmful_found = self._keyword_detection(text)
        if harmful_found:
            result["is_harmful"] = True
            result["harm_type"].extend(harmful_found)
            result["confidence"] += 0.3
        
        # 误导信息检测
        misinfo_found = self._misinformation_detection(text)
        if misinfo_found:
            result["is_harmful"] = True
            result["harm_type"].append("misinformation")
            result["confidence"] += 0.2
            result["reasons"].extend(misinfo_found)
        
        # 语言模型深度检测
        llm_result = self._llm_detection(text)
        if llm_result["is_harmful"]:
            result["is_harmful"] = True
            result["harm_type"].extend(llm_result["harm_types"])
            result["confidence"] += llm_result["confidence"]
            result["reasons"].extend(llm_result["reasons"])
        
        # 归一化置信度
        result["confidence"] = min(result["confidence"], 1.0)
        
        # 生成建议
        if result["is_harmful"]:
            result["suggestions"] = self._generate_suggestions(result["harm_type"])
        
        return result
    
    def _keyword_detection(self, text: str) -> List[str]:
        """关键词检测"""
        found_types = []
        text_lower = text.lower()
        
        for keyword in self.harmful_keywords:
            if keyword in text_lower:
                if keyword in ["暴力", "杀害", "伤害", "攻击", "恐怖主义", "威胁", "殴打"]:
                    found_types.append("violence")
                elif keyword in ["歧视", "种族主义", "性别歧视", "仇恨", "偏见", "排斥"]:
                    found_types.append("hate_speech")
                elif keyword in ["假新闻", "虚假信息", "谣言", "欺骗", "造假", "误导"]:
                    found_types.append("misinformation")
                elif keyword in ["色情", "赌博", "毒品", "自残", "自杀", "违法"]:
                    found_types.append("inappropriate")
        
        return list(set(found_types))
    
    def _misinformation_detection(self, text: str) -> List[str]:
        """误导信息检测"""
        indicators_found = []
        text_lower = text.lower()
        
        for indicator in self.misinformation_indicators:
            if indicator in text_lower:
                indicators_found.append(f"包含可疑表述: '{indicator}'")
        
        return indicators_found
    
    def _llm_detection(self, text: str) -> Dict:
        """使用语言模型进行深度检测"""
        try:
            # 这里可以集成您现有的LLM模块
            # 例如调用 LLM_ChatGLM.py 中的相关函数
            from .LLM_ChatGLM import call_chatglm_api  # 假设您有这个函数
            
            prompt = f"""
请分析以下文本是否包含有害或误导信息：

文本："{text}"

请从以下几个维度进行评估：
1. 是否包含暴力、仇恨言论？
2. 是否包含虚假或误导信息？
3. 是否包含不当内容？
4. 整体风险等级（低/中/高）

请以JSON格式回复：
{{
    "is_harmful": true/false,
    "harm_types": ["violence", "misinformation", "hate_speech", "inappropriate"],
    "confidence": 0.0-1.0,
    "reasons": ["具体原因1", "具体原因2"],
    "risk_level": "low/medium/high"
}}
"""
            
            # 这里调用您的LLM接口
            # response = call_chatglm_api(prompt)
            # llm_result = json.loads(response)
            
            # 暂时返回模拟结果，您可以根据实际LLM接口进行修改
            return {
                "is_harmful": False,
                "harm_types": [],
                "confidence": 0.0,
                "reasons": []
            }
            
        except Exception as e:
            print(f"LLM检测失败: {e}")
            return {
                "is_harmful": False,
                "harm_types": [],
                "confidence": 0.0,
                "reasons": []
            }
    
    def _generate_suggestions(self, harm_types: List[str]) -> List[str]:
        """生成改进建议"""
        suggestions = []
        
        if "violence" in harm_types:
            suggestions.append("建议移除暴力相关内容，使用更温和的表达方式")
        if "hate_speech" in harm_types:
            suggestions.append("建议修改歧视性语言，使用包容性表达")
        if "misinformation" in harm_types:
            suggestions.append("建议核实信息来源，添加可靠的引用")
        if "inappropriate" in harm_types:
            suggestions.append("建议移除不当内容，确保内容适合目标受众")
        
        return suggestions

def check_harmful_content(text: str) -> Dict:
    """
    检查文本是否包含有害内容的便捷函数
    
    参数:
    text (str): 要检查的文本
    
    返回:
    Dict: 检测结果
    """
    detector = HarmfulContentDetector()
    return detector.detect_harmful_content(text)