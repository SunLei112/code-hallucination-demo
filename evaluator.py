from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os

load_dotenv()

llm = ChatOpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL"),
    model=os.getenv("LLM_MODEL"),
    temperature=0.3
)

def generate_code(query: str) -> str:
    prompt = "你是Python工程师，只输出代码，不要多余解释。需求：" + query
    resp = llm.invoke(prompt)
    return resp.content

def detect_hallucination(user_query: str, model_code: str) -> str:
    check_prompt = (
        "你是代码幻觉检测器。判断下面代码是否存在幻觉（虚构库/函数/接口）。\n"
        "用户需求：" + user_query + "\n"
        "生成代码：\n```python\n" + model_code + "\n```\n"
        "只返回JSON，不要任何别的文字：\n"
        '{\n    "is_hallucination": true/false,\n    "reason": "说明原因",\n    "risk_level": "高/中/低"\n}'
    )
    resp = llm.invoke(check_prompt)
    return resp.content
