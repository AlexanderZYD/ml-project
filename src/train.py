import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

print("程序开始运行...")

# 确保 results 文件夹存在
os.makedirs("../results", exist_ok=True)

# 读取数据
df = pd.read_csv("../data/diabetes.csv")

# 特征和标签
X = df.iloc[:, :-1]
y = df.iloc[:, -1]

# 划分数据
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 模型
model = RandomForestClassifier(n_estimators=70, max_depth=3, random_state=42)
model.fit(X_train, y_train)

# 保存
joblib.dump(model, "../results/model.pkl")
joblib.dump((X_test, y_test), "../results/test_data.pkl")

print("训练完成 ✅")