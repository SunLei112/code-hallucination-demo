# 大模型代码幻觉检测 Demo
## 项目简介
检测大模型生成Python代码时的幻觉问题（编造不存在函数、接口、类）
流程：
1. 从 test_cases.py 读取批量测试用例
2. 调用硅基流动Qwen2.5生成Python代码，提示词约束禁止编造API
3. LLM作为评审器，自动检测幻觉，输出结构化JSON：是否幻觉、原因、风险等级
4. 批量汇总全部用例结果

## 技术栈
Python、LangChain、langchain-openai、python-dotenv

## 项目结构
code-hallucination-demo/
├── .env.example        # 环境变量模板，填写 API Key
├── .gitignore          # 忽略不需要提交的文件
├── evaluator.py        # 幻觉评审模块，负责判断代码是否幻觉
├── main.py             # 程序入口，调度整个流程
├── requirements.txt    # 依赖清单
└── test_cases.py       # 批量测试提示词用例
