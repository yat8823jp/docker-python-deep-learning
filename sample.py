"""
機械学習入門サンプル: JSONファイルからデータを読み込んで分類
"""

import json
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# 出力フォルダの作成
OUTPUT_DIR = 'publish'
os.makedirs(OUTPUT_DIR, exist_ok=True)
print(f"出力フォルダ: {OUTPUT_DIR}")
print("=" * 50)

# JSONファイルからデータを読み込み
print("=" * 50)
print("1. JSONファイルからデータの読み込み")
print("=" * 50)

try:
    with open('data.json', 'r', encoding='utf-8') as f:
        json_data = json.load(f)
    print("✓ data.json の読み込みに成功しました")
except FileNotFoundError:
    print("エラー: data.json が見つかりません")
    print("カレントディレクトリにdata.jsonを配置してください")
    exit(1)

# DataFrameに変換
df = pd.DataFrame(json_data['data'])
print(f"\n説明: {json_data.get('description', 'なし')}")
print(f"データの形状: {df.shape}")
print(f"\n最初の10行:\n{df.head(10)}")
print(f"\n基本統計量:\n{df.describe()}")

# 特徴量とターゲットに分離
feature_names = json_data['feature_names']
target_name = 'species'

X = df[feature_names].values
y = df[target_name].values

# ラベルをエンコード
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)
target_names = label_encoder.classes_

print(f"\n特徴量の数: {len(feature_names)}")
print(f"クラスの数: {len(target_names)}")
print(f"クラス名: {', '.join(target_names)}")

# データの可視化
print("\n" + "=" * 50)
print("2. データの可視化")
print("=" * 50)

plt.figure(figsize=(12, 4))

# 特徴量の散布図
plt.subplot(1, 2, 1)
for species in target_names:
    subset = df[df[target_name] == species]
    plt.scatter(subset[feature_names[0]], subset[feature_names[1]], 
                label=species, alpha=0.6, s=50)
plt.xlabel(feature_names[0])
plt.ylabel(feature_names[1])
plt.title('データの分布')
plt.legend()
plt.grid(True, alpha=0.3)

# 相関ヒートマップ
plt.subplot(1, 2, 2)
corr_matrix = df[feature_names].corr()
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, fmt='.2f')
plt.title('特徴量の相関マトリックス')

plt.tight_layout()
output_path = os.path.join(OUTPUT_DIR, 'data_visualization.png')
plt.savefig(output_path, dpi=100, bbox_inches='tight')
print(f"✓ 可視化を '{output_path}' に保存しました")

# データの分割
print("\n" + "=" * 50)
print("3. データの前処理と分割")
print("=" * 50)

X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.3, random_state=42, stratify=y_encoded
)
print(f"訓練データ: {X_train.shape[0]} サンプル")
print(f"テストデータ: {X_test.shape[0]} サンプル")

# データの標準化
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print("✓ データを標準化しました")

# モデルの訓練
print("\n" + "=" * 50)
print("4. モデルの訓練")
print("=" * 50)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)
print("✓ ランダムフォレストモデルを訓練しました")

# 予測と評価
print("\n" + "=" * 50)
print("5. モデルの評価")
print("=" * 50)

y_pred = model.predict(X_test_scaled)
accuracy = accuracy_score(y_test, y_pred)
print(f"正解率: {accuracy:.2%}")

print("\n詳細なレポート:")
print(classification_report(y_test, y_pred, target_names=target_names))

# 混同行列の可視化
plt.figure(figsize=(8, 6))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=target_names, yticklabels=target_names)
plt.xlabel('予測')
plt.ylabel('実際')
plt.title('混同行列')
plt.tight_layout()
output_path = os.path.join(OUTPUT_DIR, 'confusion_matrix.png')
plt.savefig(output_path, dpi=100, bbox_inches='tight')
print(f"\n✓ 混同行列を '{output_path}' に保存しました")

# 特徴量の重要度
print("\n" + "=" * 50)
print("6. 特徴量の重要度")
print("=" * 50)

feature_importance = pd.DataFrame({
    '特徴量': feature_names,
    '重要度': model.feature_importances_
}).sort_values('重要度', ascending=False)
print(feature_importance)

plt.figure(figsize=(10, 6))
plt.barh(feature_importance['特徴量'], feature_importance['重要度'])
plt.xlabel('重要度')
plt.title('特徴量の重要度')
plt.tight_layout()
output_path = os.path.join(OUTPUT_DIR, 'feature_importance.png')
plt.savefig(output_path, dpi=100, bbox_inches='tight')
print(f"\n✓ 特徴量の重要度を '{output_path}' に保存しました")

# サンプル予測
print("\n" + "=" * 50)
print("7. サンプルデータで予測")
print("=" * 50)

sample_data = X_test[:3]
sample_scaled = scaler.transform(sample_data)
predictions = model.predict(sample_scaled)
predicted_species = label_encoder.inverse_transform(predictions)

for i, (data, pred) in enumerate(zip(sample_data, predicted_species)):
    print(f"サンプル{i+1}: {dict(zip(feature_names, data))}")
    print(f"  → 予測: {pred}\n")

print("=" * 50)
print("分析完了!")
print("=" * 50)
print(f"\n生成されたファイル({OUTPUT_DIR}フォルダ内):")
print("  - data_visualization.png")
print("  - confusion_matrix.png")
print("  - feature_importance.png")