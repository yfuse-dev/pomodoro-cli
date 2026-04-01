import json
import os
import tempfile
import unittest
from unittest.mock import patch

import logger


class LoggerTest(unittest.TestCase):
    def test_save_and_load_round_trip(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_path = os.path.join(tmpdir, "pomodoro_log.json")
            session = {
                "start_time": "2026-04-01T10:00:00",
                "end_time": "2026-04-01T12:00:00",
                "completed_cycles": 4,
                "total_work_seconds": 6000,
                "interrupted": False,
            }

            with patch.object(logger, "LOG_FILE", log_path):
                logger.save_session(session)
                self.assertEqual(logger.load_sessions(), [session])

    def test_load_sessions_returns_empty_list_when_file_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_path = os.path.join(tmpdir, "missing.json")
            with patch.object(logger, "LOG_FILE", log_path):
                self.assertEqual(logger.load_sessions(), [])

    def test_load_sessions_recovers_from_broken_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            log_path = os.path.join(tmpdir, "pomodoro_log.json")
            with open(log_path, "w", encoding="utf-8") as file:
                file.write("{broken json")

            with patch.object(logger, "LOG_FILE", log_path):
                self.assertEqual(logger.load_sessions(), [])
                with open(log_path, "r", encoding="utf-8") as file:
                    self.assertEqual(json.load(file), {"sessions": []})


if __name__ == "__main__":
    unittest.main()
