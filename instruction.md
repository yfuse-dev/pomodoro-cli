# CLIポモドーロタイマー 実装指示書

## 概要
Python標準ライブラリのみで動作するCLIポモドーロタイマーを実装する。

## 技術スタック
- Python 3.10+
- 外部ライブラリなし（標準ライブラリのみ: `time`, `json`, `argparse`, `datetime`, `os`, `sys`）
- テスト: `unittest`（標準ライブラリ）

## ファイル構成と各ファイルの役割

### `pomodoro.py`（エントリポイント）
- `argparse` でコマンドライン引数を処理
- 引数なし: タイマーを開始
- `--stats`: 統計情報を表示して終了
- `--work MINUTES`: 作業時間を変更（デフォルト25分）
- `--short-break MINUTES`: 短休憩時間を変更（デフォルト5分）
- `--long-break MINUTES`: 長休憩時間を変更（デフォルト15分）
- `main()` 関数を定義し、`if __name__ == "__main__"` から呼び出す

### `timer.py`（タイマーロジック）
- `PomodoroTimer` クラスを定義

```python
class PomodoroTimer:
    def __init__(self, work_min: int = 25, short_break_min: int = 5, long_break_min: int = 15):
        ...

    def run(self) -> dict:
        """
        ポモドーロサイクルを実行する。
        4サイクル（作業→短休憩を3回、作業→長休憩を1回）を1セットとする。
        戻り値: セッションログ（dict）
        {
            "start_time": "2026-04-01T10:00:00",
            "end_time": "2026-04-01T12:00:00",
            "completed_cycles": 4,
            "total_work_seconds": 6000,
            "interrupted": false
        }
        """
        ...

    def _countdown(self, minutes: int, label: str) -> int:
        """
        カウントダウンを実行する。
        ターミナルに "\r" で上書きしながら残り時間を表示。
        表示形式: "[作業 1/4] 24:59"
        戻り値: 実際に経過した秒数
        """
        ...
```

- `Ctrl+C` (KeyboardInterrupt) をキャッチし、中断時もそこまでの経過を返す
- `interrupted: true` をセッションログに含める

### `logger.py`（ログ管理）
- ログファイルパス: スクリプトと同じディレクトリの `pomodoro_log.json`

```python
LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pomodoro_log.json")

def save_session(session: dict) -> None:
    """セッションログをJSONファイルに追記する。ファイルが存在しない場合は新規作成。"""
    ...

def load_sessions() -> list[dict]:
    """全セッションログを読み込む。ファイルが存在しない場合は空リストを返す。"""
    ...
```

- JSONファイルの構造: `{"sessions": [...]}`
- ファイルが存在しない場合 → 空リスト返却（エラーにしない）
- JSONが壊れている場合 → 空リストで上書き（エラーにしない）

### `stats.py`（統計表示）

```python
def show_stats(sessions: list[dict]) -> None:
    """
    統計情報をターミナルに表示する。
    - 総セッション数
    - 完了サイクル合計
    - 合計作業時間（時間:分）
    - 日別の作業時間集計
    セッションが0件の場合は「まだ記録がありません」と表示。
    """
    ...
```

表示例:
```
=== ポモドーロ統計 ===
総セッション数: 5
完了サイクル合計: 18
合計作業時間: 7時間30分

--- 日別集計 ---
2026-04-01: 2時間30分 (4サイクル)
2026-03-31: 5時間00分 (14サイクル)
```

### `tests/test_timer.py`
- `PomodoroTimer` のデフォルト値が正しいこと
- （注: 実際のカウントダウンはテストしない。ロジックの単体テストのみ）

### `tests/test_logger.py`
- `save_session` → `load_sessions` でラウンドトリップできること
- ログファイルが存在しない場合に `load_sessions` が空リストを返すこと
- 壊れたJSONファイルの場合に空リストを返すこと

### `tests/test_stats.py`
- セッション0件で「まだ記録がありません」が出力されること
- 正常なセッションデータで統計が正しく計算されること

## 命名規則
- ファイル名: snake_case
- クラス名: PascalCase
- 関数・変数: snake_case
- 定数: UPPER_SNAKE_CASE

## エッジケース
- ログファイル未存在 → 自動作成
- JSONが壊れている → 空リストとして扱う
- Ctrl+C で中断 → `interrupted: true` でログ保存
- 作業時間0分 → argparseで最小値1を設定
