import joblib
from sklearn.metrics import classification_report

# 加载模型和测试数据
model = joblib.load("../results/model.pkl")
X_test, y_test = joblib.load("../results/test_data.pkl")

# 预测
y_pred = model.predict(X_test)

# 输出评估
report = classification_report(y_test, y_pred)
print("=== 分类报告 ===")
print(report)