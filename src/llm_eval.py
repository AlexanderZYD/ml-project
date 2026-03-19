from extract import extract_answer

# 模拟 LLM 输出（更真实一点）
llm_outputs = [
    'The answer is A',
    "I think it's C",
    'Answer: B',
    'Probably D',
    'It should be A',
    'I guess A',
    'Answer is A',
    'D seems correct',
    'Option B'
]

# 真实答案
true_answers = ['A', 'C', 'B', 'D', 'A', 'A', 'A', 'D', 'B']

# 提取答案
pred_answers = [extract_answer(t) for t in llm_outputs]

# 计算准确率
correct = sum(p == t for p, t in zip(pred_answers, true_answers))
accuracy = correct / len(true_answers)

print("=== LLM评测 ===")
print("Pred:", pred_answers)
print("True:", true_answers)
print("Accuracy:", accuracy)