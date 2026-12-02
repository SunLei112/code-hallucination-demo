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
