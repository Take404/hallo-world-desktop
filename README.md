# Hallo World Desktop App

macOS用のシンプルな"Hallo World"デスクトップアプリケーション

## 🎯 プロジェクト概要

このプロジェクトは、Git Worktreeを使用した並行開発のテストケースとして作成されています。
複数のLLM（Claude CodeとCodex）が同時に異なる機能を開発できる環境を構築します。

## 🛠 技術スタック

- **言語**: Python 3.x
- **GUIフレームワーク**: PySide6 (Qt for Python)
- **バージョン管理**: Git + Git Worktree
- **開発環境**: macOS

## 📁 プロジェクト構成

```
hallo-world-desktop/
├── .git/                       # Gitリポジトリ
├── .gitignore                  # Git除外設定
├── README.md                   # このファイル
├── TASK_MANAGEMENT.md          # LLM用タスク管理ドキュメント
├── requirements.txt            # Python依存パッケージ
├── main.py                     # メインアプリケーション
├── .github/
│   └── ISSUE_TEMPLATE/
│       └── task.md            # Issueテンプレート
├── claude-code-workspace/      # Claude Code用worktree
└── codex-workspace/            # Codex用worktree
```

## 🚀 セットアップ方法

### 1. リポジトリのクローン

```bash
git clone https://github.com/YOUR_USERNAME/hallo-world-desktop.git
cd hallo-world-desktop
```

### 2. 仮想環境の作成とアクティベート

```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
```

### 3. 依存パッケージのインストール

```bash
pip install -r requirements.txt
```

### 4. アプリケーションの実行

```bash
python main.py
```

## 🔄 Git Worktree使用方法

### Worktreeの作成

```bash
# Claude Code用
git worktree add claude-code-workspace feature/claude-code-ui

# Codex用
git worktree add codex-workspace feature/codex-app-setup
```

### Worktreeの一覧表示

```bash
git worktree list
```

### Worktreeの削除

```bash
git worktree remove claude-code-workspace
git worktree remove codex-workspace
```

## 📊 開発ワークフロー

1. **タスクの確認**: `TASK_MANAGEMENT.md`で担当タスクを確認
2. **ブランチで作業**: 各worktreeで独立して開発
3. **コミット**: 作業完了後、変更をコミット
4. **プルリクエスト**: GitHubでPR作成
5. **レビュー&マージ**: mainブランチへマージ

## 🎓 学習リソース

- [PySide6公式ドキュメント](https://doc.qt.io/qtforpython-6/)
- [Git Worktree公式ドキュメント](https://git-scm.com/docs/git-worktree)

## 📝 ライセンス

MIT License

## 👥 貢献者

- Claude Code (AI Assistant)
- Codex (AI Assistant)
