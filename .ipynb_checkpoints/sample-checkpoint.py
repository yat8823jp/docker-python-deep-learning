"""
機械学習入門サンプル: アヤメの品種分類
scikit-learnの有名なIrisデータセットを使用
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# データの読み込み
print("=" * 50)
print("1. データの読み込み")
print("=" * 50)
iris = load_iris()
X = iris.data
y = iris.target

# DataFrameに変換して確認
df = pd.DataFrame(X, columns=iris.feature_names)
df['species'] = pd.Categorical.from_codes(y, iris.target_names)
print(df.head(10))
print(f"\nデータの形状: {df.shape}")
print(f"\n基本統計量:\n{df.describe()}")

# データの可視化
print("\n" + "=" * 50)
print("2. データの可視化")
print("=" * 50)
plt.figure(figsize=(12, 4))

# 特徴量の分布
plt.subplot(1, 2, 1)
for species in iris.target_names:
    subset = df[df['species'] == species]
    plt.scatter(subset['sepal length (cm)'], subset['sepal width (cm)'], 
                label=species, alpha=0.6, s=50)
plt.xlabel('がく片の長さ (cm)')
plt.ylabel('がく片の幅 (cm)')
plt.title('アヤメの特徴量分布')
plt.legend()
plt.grid(True, alpha=0.3)

# 相関ヒートマップ
plt.subplot(1, 2, 2)
corr_matrix = df.iloc[:, :4].corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0)
plt.title('特徴量の相関マトリックス')

plt.tight_layout()
plt.savefig('iris_visualization.png', dpi=100, bbox_inches='tight')
print("可視化を 'iris_visualization.png' に保存しました")

# データの分割
print("\n" + "=" * 50)
print("3. データの前処理と分割")
print("=" * 50)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)
print(f"訓練データ: {X_train.shape[0]} サンプル")
print(f"テストデータ: {X_test.shape[0]} サンプル")

# データの標準化
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print("データを標準化しました")

# モデルの訓練
print("\n" + "=" * 50)
print("4. モデルの訓練")
print("=" * 50)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)
print("ランダムフォレストモデルを訓練しました")

# 予測と評価
print("\n" + "=" * 50)
print("5. モデルの評価")
print("=" * 50)
y_pred = model.predict(X_test_scaled)
accuracy = accuracy_score(y_test, y_pred)
print(f"正解率: {accuracy:.2%}")

print("\n詳細なレポート:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

# 混同行列の可視化
plt.figure(figsize=(8, 6))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=iris.target_names, yticklabels=iris.target_names)
plt.xlabel('予測')
plt.ylabel('実際')
plt.title('混同行列')
plt.tight_layout()
plt.savefig('confusion_matrix.png', dpi=100, bbox_inches='tight')
print("\n混同行列を 'confusion_matrix.png' に保存しました")

# 特徴量の重要度
print("\n" + "=" * 50)
print("6. 特徴量の重要度")
print("=" * 50)
feature_importance = pd.DataFrame({
    '特徴量': iris.feature_names,
    '重要度': model.feature_importances_
}).sort_values('重要度', ascending=False)
print(feature_importance)

plt.figure(figsize=(10, 6))
plt.barh(feature_importance['特徴量'], feature_importance['重要度'])
plt.xlabel('重要度')
plt.title('特徴量の重要度')
plt.tight_layout()
plt.savefig('feature_importance.png', dpi=100, bbox_inches='tight')
print("\n特徴量の重要度を 'feature_importance.png' に保存しました")

print("\n" + "=" * 50)
print("分析完了!")
print("=" * 50)
