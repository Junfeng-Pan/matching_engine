import os
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from src.llm_service.models import MatchingResult
from src.llm_service.prompts import get_matching_prompt

# 加载环境变量
load_dotenv()

class LLMMatchingService:
    def __init__(self):
        # 初始化阿里云百炼的 OpenAI 兼容客户端
        self.llm = ChatOpenAI(
            openai_api_key=os.getenv("DASHSCOPE_API_KEY"),
            openai_api_base=os.getenv("DASHSCOPE_BASE_URL"),
            model_name=os.getenv("DASHSCOPE_MODEL_NAME", "qwen-max"),
            temperature=0.1  # 设低温度以保证评判的严谨性和一致性
        )
        
        # 绑定结构化输出模型
        self.structured_llm = self.llm.with_structured_output(MatchingResult)
        
        # 组装 Prompt
        self.prompt = get_matching_prompt()
        
        # 构建 LangChain 链
        self.chain = self.prompt | self.structured_llm

    def match(self, job_profile: dict, student_resume: str) -> MatchingResult:
        """
        核心匹配方法
        :param job_profile: 岗位画像字典 (JSON 数据)
        :param student_resume: 候选人简历纯文本
        :return: 结构化匹配结果 MatchingResult
        """
        # 将岗位画像转换为 JSON 字符串注入 Prompt
        job_profile_json = json.dumps(job_profile, ensure_ascii=False, indent=2)
        
        # 执行链调用
        result = self.chain.invoke({
            "job_profile_json": job_profile_json,
            "student_resume_text": student_resume
        })
        
        return result
