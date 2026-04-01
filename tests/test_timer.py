import unittest

from timer import PomodoroTimer


class PomodoroTimerTest(unittest.TestCase):
    def test_default_values(self) -> None:
        timer = PomodoroTimer()
        self.assertEqual(timer.work_min, 25)
        self.assertEqual(timer.short_break_min, 5)
        self.assertEqual(timer.long_break_min, 15)


if __name__ == "__main__":
    unittest.main()
