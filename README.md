# AI 简历匹配引擎 (Matching Engine)

基于 LangChain 和 LLM-as-a-Judge 架构，实现学生简历（PDF/Word）与岗位画像（JSON）的智能匹配评估。

## 核心功能
- **多格式解析**：支持 `.pdf` 和 `.docx` 格式的简历文本自动提取。
- **结构化匹配**：利用 Pydantic 定义严谨的评估维度（技能、门槛、职业素养）。
- **证据溯源**：AI 在评判“具备”或“缺失”时，必须从简历原文中提取证据（Evidence）。
- **LLM-as-a-Judge**：调用阿里云百炼（Qwen 系列模型）进行标准化的简历评估。

## 技术栈
- **框架**：LangChain (LCEL)
- **数据验证**：Pydantic V2
- **模型驱动**：ChatOpenAI (兼容阿里云百炼接口)
- **解析库**：PyPDF, python-docx

## 快速开始

### 1. 环境准备
确保已安装 Python 3.10+。建议使用虚拟环境：
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
```

### 2. 配置 API Key
在项目根目录创建 `.env` 文件，并填入你的阿里云百炼 API Key：
```env
DASHSCOPE_API_KEY=your_api_key_here
```

### 3. 运行测试
执行端到端匹配测试，查看 AI 评估结果：
```bash
# 运行简历解析测试
pytest tests/test_loaders.py

# 运行核心匹配引擎测试
pytest -s tests/test_matching_engine.py
```
运行完成后，可在 `tests/match_result.json` 查看详细的结构化匹配报告。

## 项目结构
```text
├── src/
│   ├── utils/            # 简历解析工具 (PDF/Docx)
│   └── llm_service/      # AI 匹配逻辑 (Models, Prompts, Chains)
├── resources/            # 测试用的简历模板与岗位画像
├── tests/                # 单元测试与集成测试
├── docs/                 # 项目设计文档
└── pyproject.toml        # 项目依赖配置
```
