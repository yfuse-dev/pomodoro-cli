import datetime
import sys
import time


class CountdownInterrupted(Exception):
    def __init__(self, elapsed_seconds: int):
        super().__init__("countdown interrupted")
        self.elapsed_seconds = elapsed_seconds


class PomodoroTimer:
    def __init__(self, work_min: int = 25, short_break_min: int = 5, long_break_min: int = 15):
        self.work_min = work_min
        self.short_break_min = short_break_min
        self.long_break_min = long_break_min

    def run(self) -> dict:
        start_time = datetime.datetime.now()
        completed_cycles = 0
        total_work_seconds = 0
        interrupted = False

        for cycle in range(1, 5):
            try:
                total_work_seconds += self._countdown(self.work_min, f"作業 {cycle}/4")
                completed_cycles += 1
            except CountdownInterrupted as exc:
                total_work_seconds += exc.elapsed_seconds
                interrupted = True
                break

            break_min = self.long_break_min if cycle == 4 else self.short_break_min
            break_label = "長休憩" if cycle == 4 else f"短休憩 {cycle}/3"

            try:
                self._countdown(break_min, break_label)
            except CountdownInterrupted:
                interrupted = True
                break

        end_time = datetime.datetime.now()
        return {
            "start_time": start_time.replace(microsecond=0).isoformat(),
            "end_time": end_time.replace(microsecond=0).isoformat(),
            "completed_cycles": completed_cycles,
            "total_work_seconds": total_work_seconds,
            "interrupted": interrupted,
        }

    def _countdown(self, minutes: int, label: str) -> int:
        total_seconds = minutes * 60
        started_at = time.monotonic()

        for remaining in range(total_seconds, 0, -1):
            mins, secs = divmod(remaining, 60)
            sys.stdout.write(f"\r[{label}] {mins:02d}:{secs:02d}")
            sys.stdout.flush()
            try:
                time.sleep(1)
            except KeyboardInterrupt:
                elapsed = min(int(time.monotonic() - started_at), total_seconds)
                sys.stdout.write("\n")
                sys.stdout.flush()
                raise CountdownInterrupted(elapsed)

        sys.stdout.write(f"\r[{label}] 00:00\n")
        sys.stdout.flush()
        return min(int(time.monotonic() - started_at), total_seconds)
