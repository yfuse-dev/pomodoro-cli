import argparse

from logger import load_sessions, save_session
from stats import show_stats
from timer import PomodoroTimer


def positive_minute(value: str) -> int:
    minutes = int(value)
    if minutes < 1:
        raise argparse.ArgumentTypeError("minutes must be at least 1")
    return minutes


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CLIポモドーロタイマー")
    parser.add_argument("--stats", action="store_true", help="統計情報を表示して終了")
    parser.add_argument("--work", type=positive_minute, default=25, help="作業時間（分）")
    parser.add_argument(
        "--short-break",
        type=positive_minute,
        default=5,
        dest="short_break",
        help="短休憩時間（分）",
    )
    parser.add_argument(
        "--long-break",
        type=positive_minute,
        default=15,
        dest="long_break",
        help="長休憩時間（分）",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.stats:
        show_stats(load_sessions())
        return 0

    timer = PomodoroTimer(
        work_min=args.work,
        short_break_min=args.short_break,
        long_break_min=args.long_break,
    )
    session = timer.run()
    save_session(session)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
