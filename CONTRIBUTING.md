# Contributing to Marp to PowerPoint Converter

まず、このプロジェクトへの貢献に興味を持っていただきありがとうございます！

## 開発環境のセットアップ

このプロジェクトは [uv](https://github.com/astral-sh/uv) を使用しています。

```bash
# uvのインストール
curl -LsSf https://astral.sh/uv/install.sh | sh

# 依存関係のインストール
uv sync

# テストの実行
uv run pytest -v

# コードフォーマット
uv run ruff format .

# Lintチェック
uv run ruff check .
```

## 貢献の方法

### バグ報告

バグを見つけた場合は、[Issues](https://github.com/s2atoru/marp-to-ppt/issues)で報告してください。以下の情報を含めてください:

- 問題の説明
- 再現手順
- 期待される動作
- 実際の動作
- 環境情報（OS、Pythonバージョンなど）

### 機能リクエスト

新しい機能の提案も歓迎します。[Issues](https://github.com/s2atoru/marp-to-ppt/issues)で提案してください。

### プルリクエスト

1. このリポジトリをフォーク
2. 新しいブランチを作成 (`git checkout -b feature/amazing-feature`)
3. 変更をコミット (`git commit -m 'feat: add amazing feature'`)
4. ブランチにプッシュ (`git push origin feature/amazing-feature`)
5. プルリクエストを作成

## コーディング規約

- PEP 8に準拠
- 型ヒントを使用
- Docstringを記述（Google形式）
- テストを追加
- Ruffでフォーマットとlintを実行

## コミットメッセージ

Conventional Commitsを推奨します:

- `feat:` 新機能
- `fix:` バグ修正
- `docs:` ドキュメントのみの変更
- `style:` コードの意味に影響しない変更（フォーマットなど）
- `refactor:` リファクタリング
- `test:` テストの追加・修正
- `chore:` ビルドプロセスやツールの変更

## ライセンス

貢献したコードはMITライセンスの下で公開されます。
