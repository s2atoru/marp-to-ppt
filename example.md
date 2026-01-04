---
marp: true
theme: default
paginate: true
---

# Marp to PowerPoint Converter
## サンプルプレゼンテーション

このファイルは、Marp to PowerPoint Converterのサンプルです。

---

## 主な機能

- Markdownファイルを解析
- PowerPoint形式に変換
- シンプルな箇条書きに対応
- 編集可能なPPTXファイルを生成

---

## 使い方

### 基本的なコマンド

```bash
uv run marp-to-ppt input.md output.pptx
```

### オプション

- `--use-default-font-size`: デフォルトフォントサイズを使用

---

## サポートされる要素

### テキスト要素

- タイトルスライド（`#`）
- スライドタイトル（`##`）
- 箇条書き
  - ネストされた箇条書き
  - 複数レベルのインデント

---

## インストール方法

1. uvをインストール
2. プロジェクトをクローン
3. 依存関係をインストール

```bash
uv sync
```

---

## 変換例

### 入力（Markdown）

```markdown
## スライドタイトル
- 項目1
- 項目2
  - サブ項目
```

### 出力

PowerPointファイルとして保存され、自由に編集可能です。

---

## 利点

- **シンプル**: Markdownで簡単に作成
- **編集可能**: PowerPointで自由に編集
- **互換性**: 標準的なPPTX形式

---

## ライセンス

MIT License

---

# ご清聴ありがとうございました

質問はありますか？
