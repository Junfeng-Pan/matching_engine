import os
import pytest
from src.utils.loaders import load_resume_text

# 获取资源文件的绝对路径
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES_DIR = os.path.join(BASE_DIR, "resources", "files")

@pytest.mark.parametrize("file_name, output_name", [
    ("测试简历01.docx", "parsed_resume_01.txt"),
    ("测试简历02.pdf", "parsed_resume_02.txt")
])
def test_load_real_resumes(file_name, output_name):
    """测试解析真实的简历文件，并将结果输出到文件"""
    file_path = os.path.join(RES_DIR, file_name)
    
    # 1. 执行解析
    parsed_text = load_resume_text(file_path)
    
    # 2. 验证解析结果不为空
    assert len(parsed_text) > 0, f"{file_name} 解析出的文本为空"
    
    # 3. 将解析出的内容输出到 tests/ 目录下的文件中
    output_path = os.path.join(BASE_DIR, "tests", output_name)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"--- Parsed Content from {file_name} ---\n\n")
        f.write(parsed_text)
    
    print(f"\n[Success] {file_name} 解析完成，结果已保存至 {output_path}")

def test_file_not_found():
    """测试文件不存在的情况"""
    with pytest.raises(FileNotFoundError):
        load_resume_text("non_existent_file.pdf")

def test_unsupported_format():
    """测试不支持的格式"""
    with pytest.raises(ValueError, match="不支持的文件格式"):
        # 假设根目录下有一个 pyproject.toml
        load_resume_text("pyproject.toml")
