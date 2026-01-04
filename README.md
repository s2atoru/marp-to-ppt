# Marp to PowerPoint Converter

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)

Marpマークダウンプレゼンテーションを編集可能なPowerPoint (.pptx) ファイルに変換するPythonアプリケーションです。

## 特徴

- Marpマークダウンファイルを解析してPowerPointに変換
- シンプルな箇条書きに対応
- デフォルトのPowerPointテンプレートを使用（編集しやすさを優先）
- コマンドラインから簡単に実行可能
- PDF出力にも対応（Marp CLI使用）

## インストール

このプロジェクトは [uv](https://github.com/astral-sh/uv) を使用して管理されています。

### uvのインストール

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 方法1: uvツールとしてグローバルインストール（推奨）

GitHubから直接インストール:

```bash
uv tool install git+https://github.com/s2atoru/marp-to-ppt.git
```

ローカルからインストール:

```bash
# リポジトリをクローン
git clone https://github.com/s2atoru/marp-to-ppt.git
cd marp-to-ppt

# ツールとしてインストール
uv tool install .
```

インストール後は、どこからでも`marp-to-ppt`コマンドが使用できます:

```bash
marp-to-ppt input.md output.pptx
```

### 方法2: 開発環境としてセットアップ

```bash
# リポジトリをクローン
git clone https://github.com/s2atoru/marp-to-ppt.git
cd marp-to-ppt

# 依存関係のインストールと仮想環境の作成
uv sync
```

開発環境では`uv run`を使用:

```bash
uv run marp-to-ppt input.md output.pptx
```

## PDF生成機能（オプション）

このツールは、Marp CLIを使用してMarkdownファイルから直接PDFを生成することもできます。

### Marp CLIのインストール

PDF生成機能を使用するには、Marp CLIのインストールが必要です:

**Node.js/npmを使用:**

```bash
npm install -g @marp-team/marp-cli
```

**Homebrewを使用（macOS）:**

```bash
brew install marp-cli
```

**インストール確認:**

```bash
marp --version
```

### PDF生成の使用例

**グローバルインストール後:**

```bash
# PowerPointとPDFの両方を生成
marp-to-ppt input.md --pdf

# 出力ファイル名を指定してPDFも生成
marp-to-ppt input.md output.pptx --pdf
```

**開発環境（uv sync後）:**

```bash
# PowerPointとPDFの両方を生成
uv run marp-to-ppt input.md --pdf
```

生成されたPDFは、Marpのスタイリングを保持し、プレゼンテーション用に最適化されています。

## 使い方

### 基本的な使用方法

**グローバルインストール後:**

```bash
# 入力ファイルと同じ名前で.pptxファイルを生成
marp-to-ppt input.md

# 出力ファイル名を指定
marp-to-ppt input.md output.pptx

# PowerPointのデフォルトフォントサイズを使用
marp-to-ppt input.md output.pptx --use-default-font-size
```

**開発環境（uv sync後）:**

```bash
# uv runを使用
uv run marp-to-ppt input.md
uv run marp-to-ppt input.md output.pptx --use-default-font-size
```

### オプション

- `--use-default-font-size`: PowerPointのデフォルトフォントサイズを使用します。このオプションを指定すると、カスタムフォントサイズを設定せず、PowerPointのテンプレートのデフォルト設定が適用されます。編集時により柔軟にフォントサイズを調整したい場合に便利です。
- `--pdf`: PowerPointファイルに加えて、PDFファイルも生成します。Marp CLIのインストールが必要です。

### サンプルファイルの変換

```bash
# サンプルファイルを変換（グローバルインストール後）
marp-to-ppt example.md

# デフォルトフォントサイズを使用して変換
marp-to-ppt example.md example-output.pptx --use-default-font-size

# 開発環境の場合
uv run marp-to-ppt example.md
```

## サポートされる機能

### 変換される要素

- ✅ YAMLフロントマター（メタデータとして読み込み）
- ✅ スライド区切り（`---`）
- ✅ タイトルスライド（`#`で始まる見出し）
- ✅ スライドタイトル（`##`で始まる見出し）
- ✅ 箇条書き（`-`, `*`, `•`）
- ✅ インデント付き箇条書き
- ✅ プレーンテキスト

### 変換されない要素

- ❌ カスタムCSS/スタイル
- ❌ カラム（`<div class="columns">`）
- ❌ 画像（現在未対応）
- ❌ 表
- ❌ 数式

これらの要素は、編集しやすさを優先するため、シンプルなテキストとして扱われるか、省略されます。

## 制限事項

- Marpの複雑なスタイリングは保持されません
- 画像や図表は現在サポートされていません
- HTMLタグは削除されます
- デフォルトのPowerPointテンプレートを使用するため、Marpのテーマは反映されません

これらの制限は、生成されたPowerPointファイルを**可能な限り編集しやすくする**ための設計上の選択です。

## 開発

### テストの実行

```bash
uv run pytest
```

### コードフォーマット

```bash
uv run ruff check .
uv run ruff format .
```

### 型チェック

```bash
uv run mypy src
```

## 貢献

Issue や Pull Request を歓迎します！詳細は [CONTRIBUTING.md](CONTRIBUTING.md) をご覧ください。

## ライセンス

MIT License - 詳細は [LICENSE](LICENSE) ファイルを参照してください。

## 関連リンク

- [Marp](https://marp.app/) - Markdown Presentation Ecosystem
- [python-pptx](https://python-pptx.readthedocs.io/) - Python library for creating and updating PowerPoint files
