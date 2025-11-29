# 競馬データ分析プロジェクト

Docker環境で機械学習とデータ分析を行うためのプロジェクトです。JRA（日本中央競馬会）の競馬レースデータを収集・分析し、勝利馬番の出現頻度を可視化します。

## 📋 目次

- [プロジェクト概要](#プロジェクト概要)
- [必要な環境](#必要な環境)
- [セットアップ](#セットアップ)
- [使い方](#使い方)
- [ファイル構成](#ファイル構成)
- [分析内容](#分析内容)
- [注意事項](#注意事項)

## 🎯 プロジェクト概要

このプロジェクトは、競馬レースの勝利馬番データを収集・分析し、以下の情報を可視化します：

- 馬番別の勝利回数
- 勝利数の分布（円グラフ）
- 累積分布
- 月別・馬番別の勝利数ヒートマップ
- 統計分析（平均、中央値、標準偏差）

## 💻 必要な環境

- Docker
- 2GB以上のメモリ
- インターネット接続（初回ビルド時）

## 🚀 セットアップ

### 1. プロジェクトファイルの準備

以下のファイルを同じディレクトリに配置してください：

```
project/
├── Dockerfile
├── requirements.txt
├── README.md
├── jra_scraper.py
├── keiba_analysis.py
└── data.json (オプション)
```

### 2. Dockerイメージのビルド

```bash
docker build -t ml-python .
```

**初回ビルドには数分かかります。**

## 📖 使い方

### 基本的な実行方法

#### 1. JRAデータ収集 + 分析の一括実行

```bash
docker run -it -v $(pwd):/app ml-python bash
python jra_scraper.py
```

**このコマンドで実行される処理：**
- 過去3ヶ月分の競馬レースデータを生成（サンプルデータ）
- `keiba_data.json`にデータを保存
- 自動的に`keiba_analysis.py`を実行
- `publish/keiba_analysis.png`にグラフを出力

#### 2. 分析のみを実行（既存データを使用）

既に`keiba_data.json`がある場合：

```bash
docker run -it -v $(pwd):/app ml-python bash
python keiba_analysis.py
```

#### 3. サンプルの機械学習プログラムを実行

アヤメデータセットの分類サンプル：

```bash
docker run -it -v $(pwd):/app ml-python bash
python sample.py
```

**必要なファイル：** `data.json`（アヤメデータセット）

#### 4. Jupyter Notebookを起動

対話的に分析を行いたい場合：

```bash
docker run -p 8888:8888 -v $(pwd):/app ml-python
```

ブラウザに表示されるURL（`http://127.0.0.1:8888/?token=...`）にアクセスしてください。

### Windows（PowerShell）での実行

Windowsで実行する場合は、`$(pwd)`を`${PWD}`に変更してください：

```powershell
docker run -it -v ${PWD}:/app ml-python bash
```

## 📁 ファイル構成

### メインファイル

| ファイル名 | 説明 |
|-----------|------|
| `Dockerfile` | Docker環境の設定ファイル |
| `requirements.txt` | Pythonライブラリの依存関係 |
| `jra_scraper.py` | JRAデータ収集スクリプト |
| `keiba_analysis.py` | 競馬データ分析スクリプト |
| `sample.py` | 機械学習サンプルプログラム |

### データファイル

| ファイル名 | 説明 |
|-----------|------|
| `keiba_data.json` | 競馬レースデータ（自動生成） |
| `data.json` | 機械学習サンプル用データ |
| `weather_data.json` | 天気データサンプル（オプション） |

### 出力ファイル

すべての出力ファイルは`publish/`ディレクトリに保存されます：

| ファイル名 | 説明 |
|-----------|------|
| `publish/keiba_analysis.png` | 競馬データ分析グラフ |
| `publish/data_visualization.png` | データ可視化グラフ |
| `publish/confusion_matrix.png` | 混同行列 |
| `publish/feature_importance.png` | 特徴量の重要度 |

## 📊 分析内容

### 競馬データ分析（keiba_analysis.py）

**生成されるグラフ（5種類）：**

1. **馬番別の勝利回数（棒グラフ）**
   - 各馬番（1-18番）の勝利数を表示
   - 平均ラインを赤い点線で表示

2. **勝利数の分布（円グラフ）**
   - 上位8馬番とその他の割合を表示

3. **勝利数の累積分布**
   - 勝利数の多い順に累積を表示

4. **月別・馬番別の勝利数ヒートマップ**
   - 月ごとの馬番別勝利数を色で表現

5. **勝利数の分布統計（箱ひげ図）**
   - 平均、中央値、標準偏差を表示

**コンソール出力：**
- データ期間
- 総レース数
- 馬番別勝利統計
- トップ5の馬番
- 偏りの有無

## ⚙️ 主要なコマンド一覧

### Docker関連

```bash
# イメージのビルド
docker build -t ml-python .

# コンテナを起動（bash）
docker run -it -v $(pwd):/app ml-python bash

# Jupyter Notebook起動
docker run -p 8888:8888 -v $(pwd):/app ml-python

# コンテナ一覧を表示
docker ps -a

# イメージ一覧を表示
docker images

# コンテナを削除
docker rm <container_id>

# イメージを削除
docker rmi ml-python
```

### Python実行

```bash
# コンテナ内で実行
python jra_scraper.py          # データ収集+分析
python keiba_analysis.py       # 分析のみ
python sample.py               # 機械学習サンプル
python weather_analysis.py     # 天気データ分析（オプション）
```

### ライブラリのインストール

```bash
# コンテナ内で追加ライブラリをインストール
pip install <package_name>

# requirements.txtを更新
pip freeze > requirements.txt
```

## 📝 カスタマイズ

### データ収集期間の変更

`jra_scraper.py`の以下の部分を変更：

```python
for weeks_ago in range(12):  # 12週間 → 任意の週数に変更
```

### 分析対象の馬番範囲の変更

`keiba_analysis.py`の以下の部分を変更：

```python
winner = int(np.random.randint(1, 19))  # 1-18番 → 任意の範囲に変更
```

### グラフのスタイル変更

`keiba_analysis.py`内のmatplotlib設定を変更：

```python
plt.rcParams['font.size'] = 10  # フォントサイズ
colors = plt.cm.viridis(...)     # カラーマップ
figsize=(18, 12)                 # 図のサイズ
```

## 🔧 トラブルシューティング

### 日本語が文字化けする

IPAフォントが正しくインストールされていない可能性があります：

```bash
# コンテナ内で実行
apt-get update
apt-get install -y fonts-ipafont-gothic fonts-ipafont-mincho
python keiba_analysis.py
```

### Docker buildが失敗する

キャッシュをクリアして再ビルド：

```bash
docker build --no-cache -t ml-python .
```

### ポートが使用中

Jupyter Notebookのポート8888が使用されている場合：

```bash
docker run -p 8889:8888 -v $(pwd):/app ml-python
# ブラウザで http://127.0.0.1:8889 にアクセス
```

### メモリ不足エラー

Dockerのメモリ設定を増やしてください（Docker Desktop設定）。

## 📚 使用ライブラリ

- **Python 3.13**
- **NumPy**: 数値計算
- **Pandas**: データ処理
- **Matplotlib**: グラフ描画
- **Seaborn**: 統計的グラフ描画
- **scikit-learn**: 機械学習
- **BeautifulSoup4**: Webスクレイピング
- **Requests**: HTTP通信

## ⚠️ 注意事項

### データの取り扱い

- このプロジェクトのサンプルデータは**デモンストレーション用**です
- 実際のJRAデータを使用する場合は、JRAの利用規約を必ず確認してください
- Webスクレイピングを行う場合は、適切なアクセス間隔（1秒以上）を設定してください

### 著作権

- JRAのデータには著作権があります
- 商用利用する場合は、必ず権利者の許諾を得てください

### スクレイピングのマナー

1. `robots.txt`を確認する
2. 適切なUser-Agentを設定する
3. サーバーに過度な負荷をかけない
4. アクセス間隔を1秒以上あける
5. データの二次配布は避ける

## 🔗 参考リンク

- [JRA公式サイト](https://www.jra.go.jp/)
- [気象庁 過去の気象データ](https://www.data.jma.go.jp/stats/etrn/)
- [Python公式ドキュメント](https://docs.python.org/ja/3/)
- [Docker公式ドキュメント](https://docs.docker.com/)
- [Matplotlib公式ドキュメント](https://matplotlib.org/)

## 📄 ライセンス

このプロジェクトは教育・学習目的で作成されています。

---

**作成日**: 2025年11月29日  
**バージョン**: 1.0.0