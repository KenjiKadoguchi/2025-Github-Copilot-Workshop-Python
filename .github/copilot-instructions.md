# Copilot Instructions for 2025-Github-Copilot-Workshop-Python

## プロジェクト概要
- Pythonによるサンプルゲームロジック（キッチン配達管理）と、基本的なアルゴリズム（Fibonacci数列、3D座標計算）を含む教育・ワークショップ用リポジトリです。
- 主要ファイル：
  - `deliverManager.py`: ゲームの配達管理ロジック（イベント、レシピ管理、シングルトンパターン、C#風の設計）
  - `Fibonacci.py`, `main.py`: Fibonacci数列計算のサンプル
  - `point.py`: 3次元座標クラス

## 重要な設計・パターン
- **イベント駆動設計**: `Event`/`EventArgs`クラスでC#のイベント風の実装。イベントハンドラー追加・削除・発火が可能。
- **シングルトンパターン**: `KitchenGameManager`と`DeliveryManager`は`get_instance()`でインスタンス管理。
- **データクラス**: `@dataclass`でレシピやキッチンオブジェクトの構造を明示。
- **レシピ判定ロジック**: 材料リストの一致判定は`deliver_recipe`で実装。完全一致のみ成功。
- **イベント通知**: レシピ生成・成功・失敗時にイベント発火。ハンドラーは`add_handler`で登録。

## 開発・実行ワークフロー
- **実行例**: `deliverManager.py`の末尾にサンプル実行コードあり。`python deliverManager.py`で動作確認。
- **Fibonacci/Point3D**: `main.py`や`Fibonacci.py`は関数サンプル。直接呼び出し可能。
- **依存関係**: 標準ライブラリのみ使用。追加パッケージ不要。
- **テスト**: 明示的なテストコードは未実装。サンプル実行部で動作確認。

## コーディング規約・注意点
- **日本語コメント**: 主要ロジックは日本語コメントで解説。
- **クラス設計**: C#/Unity風の命名・設計（SO: ScriptableObject風、Managerクラス）。
- **イベント利用例**: `on_recipe_spawned.add_handler(...)`でイベントハンドラー登録。
- **レシピデータ追加**: `RecipeSO`/`RecipeListSO`に新レシピを追加し、`DeliveryManager`へ渡す。

## 参考・補足
- 詳細なワークショップ手順は[README.md](../README.md)記載の外部URL参照。
- 主要ロジックは`deliverManager.py`に集中。新規機能追加時はこの設計パターンを踏襲。

---
このドキュメントはAIエージェント向けのガイドです。不明点や追加情報が必要な場合はREADMEやコードコメントを参照してください。
