import os
import json
import pytest
from src.llm_service.chain import LLMMatchingService

# 获取资源文件的绝对路径
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES_DIR = os.path.join(BASE_DIR, "resources")

def test_job_matching_logic():
    """测试核心匹配引擎逻辑"""
    # 1. 加载测试数据
    resume_path = os.path.join(RES_DIR, "test_resume.txt")
    job_profile_path = os.path.join(RES_DIR, "test_job_profile.txt")
    
    with open(resume_path, "r", encoding="utf-8") as f:
        resume_text = f.read()
        
    with open(job_profile_path, "r", encoding="utf-8") as f:
        job_profile = json.load(f)
        
    # 2. 初始化服务并调用
    service = LLMMatchingService()
    
    print("\n[Action] 正在请求大模型进行匹配评判，请稍候...")
    result = service.match(job_profile, resume_text)
    
    # 3. 验证返回结果类型
    assert result is not None
    assert len(result.skills) > 0
    assert result.summary.matching_degree in ["高", "中", "低"]
    
    # 4. 将结果保存到文件供人工核对
    output_path = os.path.join(BASE_DIR, "tests", "match_result.json")
    with open(output_path, "w", encoding="utf-8") as f:
        # result.dict() 在 Pydantic V2 中建议使用 result.model_dump()
        json.dump(result.model_dump(), f, ensure_ascii=False, indent=2)
        
    print(f"\n[Success] 匹配测试完成！结果已保存至: {output_path}")
    print(f"匹配度评分: {result.summary.matching_degree}")
    print(f"匹配综述: {result.summary.summary}")

if __name__ == "__main__":
    # 允许直接运行此脚本进行快速测试
    test_job_matching_logic()
