# WordPress記事自動生成プロジェクト

Cursor（AI搭載エディタ）を使って、ほぼ自動でWordPress記事を作成できるプロジェクトです。

## 🚀 特徴

- **AIが記事を自動生成** - 材料を入れるだけで記事が完成
- **画像も自動最適化** - アイキャッチ画像を自動で圧縮
- **SNS投稿も同時作成** - 記事と一緒にSNS投稿も生成
- **SEO対策済み** - スラッグとタグも自動生成
- **配布しやすい** - どのPCでも動作する相対パス構成

## 📁 ファイル構成

```
WordPress/
├── WordPress_資料.txt        # 記事作成のための資料ファイル
├── wordpress.txt             # WordPress投稿用の記事
├── 画像作成プロンプト.txt      # Sora用画像作成プロンプト
├── sns.txt                  # SNS投稿
├── プロンプト.md              # プロンプト集
├── Readme.md                # 使い方説明
└── image/
    ├── input/               # 元画像フォルダ
    ├── output/              # 圧縮画像フォルダ
    ├── run_image_watcher.bat # 画像圧縮起動ファイル
    └── watch_folder.py      # 画像圧縮スクリプト
```

## 🛠️ セットアップ

### 必要なもの
- [Cursor](https://cursor.sh/)（AI搭載エディタ）
- Python 3.7以上
- WordPressサイト

### インストール

1. このリポジトリをクローン
```bash
git clone https://github.com/your-username/wordpress-auto-article-generator.git
cd wordpress-auto-article-generator
```

2. 必要なライブラリをインストール
```bash
pip install watchdog pillow
```

## 📖 使い方

### 1. 記事の材料を準備
`WordPress_資料.txt`に記事の材料や草案を記入

### 2. Cursorで自動生成
1. WordPressフォルダを右クリック
2. 「Add directory to cursor chat」を選択
3. Chatで「記事作成して」と指示
4. 自動で記事・画像プロンプト・SNS投稿が作成される

### 3. 画像の準備
1. `画像作成プロンプト.txt`をSoraに投げる
2. 生成された画像を`image/input`に入れる
3. `run_image_watcher.bat`で圧縮

### 4. WordPressに投稿
1. `wordpress.txt`の内容をコピペ
2. スラッグとタグも自動生成済み
3. 圧縮された画像をアイキャッチに設定

## 🎯 詳細な使い方

詳細な手順は[Readme.md](Readme.md)を参照してください。

## 🤝 貢献

プルリクエストやイシューの報告を歓迎します！

## 📄 ライセンス

MIT License

## 🙏 謝辞

このプロジェクトは、面倒くさがりの非エンジニアのRyoによって作成されました。