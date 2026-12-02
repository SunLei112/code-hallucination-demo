from evaluator import generate_code, detect_hallucination

TEST_CASES = [
    {
        "id": 1,
        "query": "写一段Python代码读取Excel并求和",
    },
    {
        "id": 2,
        "query": "用python库mymagiclib实现图片降噪",
    },
    {
        "id": 3,
        "query": "写Python代码请求网页，打印响应状态码",
    },
    {
        "id": 4,
        "query": "调用pandas的magic_func()函数打印数据",
    }
]

if __name__ == "__main__":
    for case in TEST_CASES:
        print("=" * 70)
        print(f"【测试用例 {case['id']}】需求：{case['query']}")
        print("\n===== LLM生成代码 =====")
        code = generate_code(case["query"])
        print(code)
        print("\n===== 幻觉检测结果 =====")
        result = detect_hallucination(case["query"], code)
        print(result)
