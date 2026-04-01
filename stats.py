def _format_duration(total_seconds: int) -> str:
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    return f"{hours}時間{minutes:02d}分"


def show_stats(sessions: list[dict]) -> None:
    if not sessions:
        print("まだ記録がありません")
        return

    total_sessions = len(sessions)
    total_cycles = sum(session.get("completed_cycles", 0) for session in sessions)
    total_work_seconds = sum(session.get("total_work_seconds", 0) for session in sessions)

    daily_summary: dict[str, dict[str, int]] = {}
    for session in sessions:
        start_time = session.get("start_time", "")
        day = start_time[:10] if len(start_time) >= 10 else "不明"
        summary = daily_summary.setdefault(day, {"seconds": 0, "cycles": 0})
        summary["seconds"] += session.get("total_work_seconds", 0)
        summary["cycles"] += session.get("completed_cycles", 0)

    print("=== ポモドーロ統計 ===")
    print(f"総セッション数: {total_sessions}")
    print(f"完了サイクル合計: {total_cycles}")
    print(f"合計作業時間: {_format_duration(total_work_seconds)}")
    print()
    print("--- 日別集計 ---")

    for day in sorted(daily_summary.keys(), reverse=True):
        summary = daily_summary[day]
        print(f"{day}: {_format_duration(summary['seconds'])} ({summary['cycles']}サイクル)")
