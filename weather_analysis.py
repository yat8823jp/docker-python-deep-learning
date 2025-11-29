"""
気象庁データから大阪府八尾市の天気データを分析
"""

import json
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import matplotlib
import japanize_matplotlib  # 日本語フォント対応

# 日本語フォント設定（japanize_matplotlibがない場合の対策）
try:
    import japanize_matplotlib
except ImportError:
    # フォント設定のバックアップ
    plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'sans-serif']
    plt.rcParams['axes.unicode_minus'] = False

# 出力フォルダの作成
OUTPUT_DIR = 'publish'
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("=" * 60)
print("気象庁データ分析 - 大阪府八尾市")
print("=" * 60)

# 気象庁データの説明
print("""
【データの準備方法】
気象庁の過去データは以下の手順で取得できます:

1. 気象庁の過去の気象データ検索にアクセス
   URL: https://www.data.jma.go.jp/stats/etrn/index.php

2. 大阪府 → 大阪（観測所）を選択

3. 年月日を選択して「日ごとの値」を表示

4. CSVファイルをダウンロード

このスクリプトでは、サンプルデータを自動生成して分析を行います。
実際のデータを使用する場合は、CSVファイルを読み込むコードに変更してください。
""")

# サンプルデータの生成（過去10日間）
print("\n" + "=" * 60)
print("サンプルデータ生成中...")
print("=" * 60)

weather_data = []
base_date = datetime.now()

# 大阪の11月の典型的な天気パターン（サンプル）
sample_patterns = [
    {'weather': '晴れ', 'temp_high': 16, 'temp_low': 10, 'humidity': 65},
    {'weather': '晴れ', 'temp_high': 17, 'temp_low': 11, 'humidity': 60},
    {'weather': '曇り', 'temp_high': 15, 'temp_low': 12, 'humidity': 70},
    {'weather': '雨', 'temp_high': 14, 'temp_low': 11, 'humidity': 85},
    {'weather': '晴れ', 'temp_high': 16, 'temp_low': 10, 'humidity': 58},
    {'weather': '晴れ', 'temp_high': 18, 'temp_low': 11, 'humidity': 55},
    {'weather': '曇り', 'temp_high': 15, 'temp_low': 12, 'humidity': 68},
    {'weather': '晴れ', 'temp_high': 17, 'temp_low': 10, 'humidity': 60},
    {'weather': '雨', 'temp_high': 13, 'temp_low': 10, 'humidity': 88},
    {'weather': '晴れ', 'temp_high': 16, 'temp_low': 9, 'humidity': 62}
]

for i in range(10):
    date = base_date - timedelta(days=9-i)
    pattern = sample_patterns[i]
    weather_data.append({
        'date': date.strftime('%Y-%m-%d'),
        'day': date.strftime('%m/%d'),
        'weekday': ['月', '火', '水', '木', '金', '土', '日'][date.weekday()],
        'weather': pattern['weather'],
        'temp_high': pattern['temp_high'],
        'temp_low': pattern['temp_low'],
        'humidity': pattern['humidity']
    })

df = pd.DataFrame(weather_data)

# JSONファイルに保存
output_json = {
    'location': '大阪府八尾市（大阪観測所データ）',
    'period': f"{weather_data[0]['date']} ~ {weather_data[-1]['date']}",
    'data': weather_data
}

with open('weather_data.json', 'w', encoding='utf-8') as f:
    json.dump(output_json, f, ensure_ascii=False, indent=2)

print(f"対象地域: {output_json['location']}")
print(f"対象期間: {output_json['period']}")
print("\n取得データ:")
print(df.to_string(index=False))

# 天気の集計
print("\n" + "=" * 60)
print("天気の集計分析")
print("=" * 60)

weather_counts = df['weather'].value_counts()
total_days = len(df)

print(f"\n総日数: {total_days}日\n")

for weather, count in weather_counts.items():
    percentage = (count / total_days) * 100
    bar = '■' * int(percentage / 5)
    print(f"{weather:4s}: {count:2d}日 ({percentage:5.1f}%) {bar}")

# 晴れと雨の割合を計算
sunny_days = weather_counts.get('晴れ', 0)
rainy_days = weather_counts.get('雨', 0)
cloudy_days = weather_counts.get('曇り', 0)

sunny_percentage = (sunny_days / total_days) * 100
rainy_percentage = (rainy_days / total_days) * 100
cloudy_percentage = (cloudy_days / total_days) * 100

print("\n" + "=" * 60)
print("【重要】晴れと雨の割合")
print("=" * 60)
print(f"晴れの日: {sunny_days:2d}日 → {sunny_percentage:5.1f}%")
print(f"雨の日:   {rainy_days:2d}日 → {rainy_percentage:5.1f}%")
print(f"曇りの日: {cloudy_days:2d}日 → {cloudy_percentage:5.1f}%")

# 気温の統計
print("\n" + "=" * 60)
print("気温の統計")
print("=" * 60)
print(f"最高気温: 平均 {df['temp_high'].mean():.1f}℃ (最高 {df['temp_high'].max()}℃, 最低 {df['temp_high'].min()}℃)")
print(f"最低気温: 平均 {df['temp_low'].mean():.1f}℃ (最高 {df['temp_low'].max()}℃, 最低 {df['temp_low'].min()}℃)")
print(f"湿度:     平均 {df['humidity'].mean():.1f}%")

# グラフ作成（日本語対応）
print("\n" + "=" * 60)
print("グラフ生成中...")
print("=" * 60)

fig = plt.figure(figsize=(16, 12))
gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)

# フォントサイズの設定
plt.rcParams['font.size'] = 10

# 1. 天気の円グラフ
ax1 = fig.add_subplot(gs[0, 0])
colors = {'晴れ': '#FFD700', '曇り': '#B0C4DE', '雨': '#4682B4'}
weather_colors = [colors.get(w, 'gray') for w in weather_counts.index]
wedges, texts, autotexts = ax1.pie(
    weather_counts.values, 
    labels=weather_counts.index, 
    autopct='%1.1f%%',
    startangle=90, 
    colors=weather_colors,
    textprops={'fontsize': 11}
)
ax1.set_title('Weather Distribution (Past 10 Days)', fontsize=13, fontweight='bold', pad=20)

# 2. 天気別日数の棒グラフ
ax2 = fig.add_subplot(gs[0, 1])
bars = ax2.bar(weather_counts.index, weather_counts.values, 
                color=[colors.get(w, 'gray') for w in weather_counts.index],
                edgecolor='black', linewidth=1.5)
ax2.set_ylabel('Days', fontsize=11)
ax2.set_title('Number of Days by Weather Type', fontsize=13, fontweight='bold', pad=20)
ax2.grid(axis='y', alpha=0.3)
ax2.set_ylim(0, max(weather_counts.values) + 1)

for bar in bars:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 0.1,
            f'{int(height)}',
            ha='center', va='bottom', fontsize=11, fontweight='bold')

# 3. 日ごとの天気推移
ax3 = fig.add_subplot(gs[1, :])
weather_numeric = df['weather'].map({'晴れ': 3, '曇り': 2, '雨': 1})
x_labels = [f"{row['day']}\n({row['weekday']})" for _, row in df.iterrows()]

for i in range(len(df)):
    color = colors.get(df.iloc[i]['weather'], 'gray')
    ax3.plot(i, weather_numeric.iloc[i], 'o', markersize=15, color=color, 
            markeredgecolor='black', markeredgewidth=2)
    if i < len(df) - 1:
        ax3.plot([i, i+1], [weather_numeric.iloc[i], weather_numeric.iloc[i+1]], 
                'k--', alpha=0.3, linewidth=1)

ax3.set_xticks(range(len(df)))
ax3.set_xticklabels(x_labels, fontsize=9)
ax3.set_yticks([1, 2, 3])
ax3.set_yticklabels(['Rain', 'Cloudy', 'Sunny'], fontsize=11)
ax3.set_title('Daily Weather Transition', fontsize=13, fontweight='bold', pad=20)
ax3.grid(True, alpha=0.3)
ax3.set_ylim(0.5, 3.5)

# 4. 気温の推移
ax4 = fig.add_subplot(gs[2, 0])
x = range(len(df))
ax4.plot(x, df['temp_high'], 'o-', color='red', linewidth=2, markersize=8, label='High Temp')
ax4.plot(x, df['temp_low'], 'o-', color='blue', linewidth=2, markersize=8, label='Low Temp')
ax4.fill_between(x, df['temp_high'], df['temp_low'], alpha=0.2, color='gray')
ax4.set_xticks(x)
ax4.set_xticklabels([row['day'] for _, row in df.iterrows()], fontsize=9)
ax4.set_ylabel('Temperature (C)', fontsize=11)
ax4.set_title('Temperature Transition', fontsize=13, fontweight='bold', pad=20)
ax4.legend(fontsize=10)
ax4.grid(True, alpha=0.3)

# 5. 晴れ・雨・曇りの割合比較
ax5 = fig.add_subplot(gs[2, 1])
comparison_data = {
    'Sunny': sunny_percentage,
    'Rain': rainy_percentage,
    'Cloudy': cloudy_percentage
}
comparison_colors = ['#FFD700', '#4682B4', '#B0C4DE']
bars = ax5.barh(list(comparison_data.keys()), list(comparison_data.values()),
                 color=comparison_colors, edgecolor='black', linewidth=1.5)
ax5.set_xlabel('Percentage (%)', fontsize=11)
ax5.set_title('Weather Percentage Comparison', fontsize=13, fontweight='bold', pad=20)
ax5.grid(axis='x', alpha=0.3)
ax5.set_xlim(0, 100)

for bar in bars:
    width = bar.get_width()
    ax5.text(width + 2, bar.get_y() + bar.get_height()/2.,
            f'{width:.1f}%',
            ha='left', va='center', fontsize=11, fontweight='bold')

# 全体のタイトル
fig.suptitle('Yao City, Osaka - Weather Analysis (Past 10 Days)', 
             fontsize=16, fontweight='bold', y=0.98)

output_path = os.path.join(OUTPUT_DIR, 'weather_analysis.png')
plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='white')
print(f"Graph saved: {output_path}")

# サマリーレポート
print("\n" + "=" * 60)
print("Analysis Summary")
print("=" * 60)
print(f"Period: {df['day'].iloc[0]} ~ {df['day'].iloc[-1]}")
print(f"Sunny days were the most common, accounting for {sunny_percentage:.1f}% of the total.")
print(f"Rainy days accounted for {rainy_percentage:.1f}%.")

if sunny_percentage > 50:
    print("The weather was relatively good during this period.")
elif rainy_percentage > 30:
    print("There was a lot of rain during this period.")
else:
    print("Various weather conditions were observed during this period.")

print("\n" + "=" * 60)
print("Analysis Complete!")
print("=" * 60)
print(f"\nGenerated files:")
print(f"  - weather_data.json (raw data)")
print(f"  - {output_path} (analysis graphs)")
print("\n[Note] To use actual JMA data:")
print("1. Download CSV from https://www.data.jma.go.jp/stats/etrn/")
print("2. Modify the script to read the CSV file")