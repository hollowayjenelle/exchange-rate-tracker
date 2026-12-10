import argparse

from .exchangerate import exchange_rate
from .scheduler import run_scheduler


def main():
    parser = argparse.ArgumentParser(prog="fx_rate")
    parser.add_argument(
        "command",
        choices=["fetch", "schedule"],
        nargs="?",
        default="schedule",
        help="'fetch' runs once now; 'schedule' runs daily at 05:00 (default)",
    )
    args = parser.parse_args()

    if args.command == "fetch":
        exchange_rate()
    else:
        run_scheduler()


if __name__ == "__main__":
    main()