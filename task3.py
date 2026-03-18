from __future__ import annotations

import sys
from collections import Counter


def parse_log_line(line: str) -> dict:
    parts = line.strip().split(maxsplit=3)
    if len(parts) != 4:
        raise ValueError(f"Неправильний формат рядка логу: {line.strip()}")

    date, time, level, message = parts
    return {
        "date": date,
        "time": time,
        "level": level.upper(),
        "message": message,
    }


def load_logs(file_path: str) -> list:
    logs = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                logs.append(parse_log_line(line))
            except ValueError as error:
                raise ValueError(f"Рядок {line_number}: {error}") from error

    return logs


def filter_logs_by_level(logs: list, level: str) -> list:
    normalized_level = level.upper()
    return list(filter(lambda log: log["level"] == normalized_level, logs))


def count_logs_by_level(logs: list) -> dict:
    return dict(Counter(log["level"] for log in logs))


def display_log_counts(counts: dict) -> None:
    print("Рівень логування | Кількість")
    print("-----------------|----------")

    preferred_order = ["INFO", "DEBUG", "ERROR", "WARNING"]
    displayed_levels = set()

    for level in preferred_order:
        if level in counts:
            print(f"{level:<16} | {counts[level]}")
            displayed_levels.add(level)

    for level in sorted(counts):
        if level not in displayed_levels:
            print(f"{level:<16} | {counts[level]}")


def main() -> None:
    if len(sys.argv) < 2:
        print("Необхідно вказати шлях до лог-файлу.")
        print("Використання: python task3.py /path/to/logfile.log [рівень]")
        return

    file_path = sys.argv[1]
    level = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        logs = load_logs(file_path)
    except FileNotFoundError:
        print(f"Файл '{file_path}' не знайдено.")
        return
    except ValueError as error:
        print(f"Помилка обробки логів: {error}")
        return

    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if level:
        filtered_logs = filter_logs_by_level(logs, level)
        normalized_level = level.upper()
        print()
        print(f"Деталі логів для рівня '{normalized_level}':")

        for log in filtered_logs:
            print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    main()
