import io
import unittest
from contextlib import redirect_stdout

from stats import show_stats


class StatsTest(unittest.TestCase):
    def test_show_stats_with_no_sessions(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            show_stats([])

        self.assertIn("まだ記録がありません", buffer.getvalue())

    def test_show_stats_with_sessions(self) -> None:
        sessions = [
            {
                "start_time": "2026-04-01T10:00:00",
                "end_time": "2026-04-01T11:00:00",
                "completed_cycles": 4,
                "total_work_seconds": 7200,
                "interrupted": False,
            },
            {
                "start_time": "2026-03-31T09:00:00",
                "end_time": "2026-03-31T10:00:00",
                "completed_cycles": 2,
                "total_work_seconds": 1800,
                "interrupted": True,
            },
        ]

        buffer = io.StringIO()
        with redirect_stdout(buffer):
            show_stats(sessions)

        output = buffer.getvalue()
        self.assertIn("総セッション数: 2", output)
        self.assertIn("完了サイクル合計: 6", output)
        self.assertIn("合計作業時間: 2時間30分", output)
        self.assertIn("2026-04-01: 2時間00分 (4サイクル)", output)
        self.assertIn("2026-03-31: 0時間30分 (2サイクル)", output)


if __name__ == "__main__":
    unittest.main()
