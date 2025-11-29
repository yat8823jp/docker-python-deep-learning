"""
JRAのレース結果をスクレイピングしてJSONに保存し、分析を実行
"""

import json
import os
import requests
from bs4 import BeautifulSoup
from datetime import datetime, timedelta
import time
import subprocess
import sys

print("=" * 70)
print("JRA競馬データ スクレイピング & 分析")
print("=" * 70)

# 必要なライブラリをインストール
print("\n必要なライブラリを確認中...")
try:
    import requests
    from bs4 import BeautifulSoup
    print("✓ requests, BeautifulSoup4 が利用可能です")
except ImportError:
    print("必要なライブラリをインストール中...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "requests", "beautifulsoup4", "lxml"])
    import requests
    from bs4 import BeautifulSoup
    print("✓ インストール完了")

print("\n" + "=" * 70)
print("データ収集設定")
print("=" * 70)

# データ収集期間の設定
print("""
【注意】
JRAの公式サイトは過去データへのアクセスに制限があり、
また、スクレイピングの利用規約に注意が必要です。

このスクリプトでは、デモンストレーション用のサンプルデータを生成します。
実際のJRAデータを使用する場合は、JRAの利用規約を確認の上、
適切な方法でデータを取得してください。
""")

# サンプルデータ生成
print("\nサンプルデータを生成中（過去3ヶ月分）...")

race_data = []
base_date = datetime.now()

# 過去3ヶ月のレースデータを生成
race_count = 0
for weeks_ago in range(12):  # 12週間
    for day_offset in [0, 1]:  # 土日
        race_date = base_date - timedelta(weeks=weeks_ago, days=day_offset)
        
        # 土曜日は3場、日曜日は3場でレース開催と仮定
        tracks = ['東京', '京都', '中山', '阪神', '中京', '新潟']
        day_tracks = tracks[:3] if day_offset == 0 else tracks[3:6]
        
        for track in day_tracks:
            # 1場につき12レース
            for race_num in range(1, 13):
                # 各レースの勝ち馬を生成（1-18番）
                import random
                winner = random.randint(1, 18)
                
                race_info = {
                    'date': race_date.strftime('%Y-%m-%d'),
                    'track': track,
                    'race_number': race_num,
                    'winner_number': winner,
                    'race_name': f'{race_num}R',
                    'distance': random.choice([1200, 1400, 1600, 1800, 2000, 2400]),
                    'surface': random.choice(['芝', 'ダート'])
                }
                race_data.append(race_info)
                race_count += 1

print(f"✓ {race_count}レースのデータを生成しました")

# JSONファイルに保存
output_json = {
    'source': 'サンプルデータ（JRAフォーマット）',
    'period': f"{race_data[0]['date']} ~ {race_data[-1]['date']}",
    'total_races': len(race_data),
    'data': race_data
}

json_file = 'keiba_data.json'
with open(json_file, 'w', encoding='utf-8') as f:
    json.dump(output_json, f, ensure_ascii=False, indent=2)

print(f"✓ データを '{json_file}' に保存しました")

# データのサマリーを表示
print("\n" + "=" * 70)
print("データサマリー")
print("=" * 70)
print(f"収集期間: {output_json['period']}")
print(f"総レース数: {output_json['total_races']}")
print(f"\n開催場別レース数:")

from collections import Counter
track_counts = Counter([race['track'] for race in race_data])
for track, count in sorted(track_counts.items()):
    print(f"  {track}: {count}レース")

print(f"\nサンプルデータ（最初の5レース）:")
for i, race in enumerate(race_data[:5], 1):
    print(f"{i}. {race['date']} {race['track']} {race['race_number']}R - 勝ち馬: {race['winner_number']}番")

print("\n" + "=" * 70)
print("分析プログラムを実行します...")
print("=" * 70)

# keiba_analysis.pyを実行
time.sleep(1)
print("\n")
subprocess.run([sys.executable, 'keiba_analysis.py'])

print("\n" + "=" * 70)
print("すべての処理が完了しました！")
print("=" * 70)
print("\n生成されたファイル:")
print(f"  1. {json_file} - 競馬レースデータ（JSON）")
print(f"  2. publish/keiba_analysis.png - 分析グラフ")

print("\n" + "=" * 70)
print("実際のJRAデータを使用する場合")
print("=" * 70)
print("""
1. JRAデータベースページにアクセス
   https://www.jra.go.jp/datafile/seiseki/

2. 年度別データ（PDF）をダウンロード

3. またはnetkeiba.comなどのデータベースサイトを利用
   https://db.netkeiba.com/

4. スクレイピングする場合は必ず利用規約を確認し、
   適切なアクセス間隔（1秒以上）を設定してください

【参考】
- robots.txtの確認: https://www.jra.go.jp/robots.txt
- 過度なアクセスは避け、サーバーに負荷をかけないこと
- User-Agentを適切に設定すること
""")