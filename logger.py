import json
import os

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pomodoro_log.json")


def _write_sessions(sessions: list[dict]) -> None:
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump({"sessions": sessions}, file, ensure_ascii=False, indent=2)


def save_session(session: dict) -> None:
    sessions = load_sessions()
    sessions.append(session)
    _write_sessions(sessions)


def load_sessions() -> list[dict]:
    if not os.path.exists(LOG_FILE):
        return []

    try:
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError):
        _write_sessions([])
        return []

    if not isinstance(data, dict) or not isinstance(data.get("sessions"), list):
        _write_sessions([])
        return []

    return data["sessions"]
