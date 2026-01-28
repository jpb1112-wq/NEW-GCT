from __future__ import annotations

import argparse
from datetime import datetime, timedelta

from fleet_game.core import build_sample_manager


def run_demo() -> None:
    manager = build_sample_manager()
    now = datetime.now().replace(second=0, microsecond=0)

    for entry in manager.timetable:
        manager.close_doors(entry.train_id, timestamp=entry.departure_time - timedelta(minutes=1))

    for minute in range(0, 15):
        current_time = now + timedelta(minutes=minute)
        for entry in manager.get_departure_window(current_time):
            if entry.departed_at is None:
                manager.buzz_departure(entry, current_time)

    for log in manager.logs:
        print(f"[{log.timestamp:%H:%M}] {log.message}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Fleet management game demo")
    parser.add_argument("--demo", action="store_true", help="Run a sample dispatch scenario")
    args = parser.parse_args()

    if args.demo:
        run_demo()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
