import re

def extract_answer(text):
    text = text.upper()
    
    match = re.search(r'ANSWER[:\s]*([A-D])', text)
    if match:
        return match.group(1)
    
    match = re.search(r'\b([A-D])\b', text)
    if match:
        return match.group(1)
    
    return None

# 测试代码
if __name__ == "__main__":
    llm_outputs = [
        'The answer is A',
        "I think it's C",
        'Answer: B',
        'Probably D',
        'It should be A'
    ]

    extracted = [extract_answer(t) for t in llm_outputs]
    print("=== 提取结果 ===")
    print(extracted)