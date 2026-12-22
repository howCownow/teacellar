# === Stage 20: Серии по дням ===
# Project: TeaCellar
from __future__ import annotations


def group_consecutive_days(actions: list[dict]) -> list[list[dict]]:
    grouped: list[list[dict]] = []
    current: list[dict] = []
    previous_day: int | None = None

    for action in actions:
        day = action.get("day")
        if day is None or not isinstance(day, int):
            continue
        if previous_day is not None and day == previous_day + 1:
            current.append(action)
        else:
            if current:
                grouped.append(current)
            current = [action]
        previous_day = day

    if current:
        grouped.append(current)

    return grouped


def summarize_by_day(
    actions: list[dict],
    key: str,
    limit: int | None = None,
) -> dict[str, int]:
    summary: dict[str, int] = {}

    for action in actions:
        day = action.get("day")
        if day is None or not isinstance(day, int):
            continue
        count = summary.get(day, 0) + 1
        summary[day] = count

    if limit is not None:
        summary = dict(sorted(summary.items())[:limit])

    return summary


def find_streak(actions: list[dict]) -> list[int]:
    ordered = sorted(
        (a["day"] for a in actions if isinstance(a.get("day"), int)),
        reverse=True,
    )

    streak: list[int] = []
    previous: int | None = None

    for day in ordered:
        if previous is not None and day == previous - 1:
            streak.append(day)
        else:
            if streak:
                break
            streak = [day]
        previous = day

    return streak


def consecutive_days_count(actions: list[dict]) -> int:
    ordered = sorted(
        (a["day"] for a in actions if isinstance(a.get("day"), int))
    )

    longest = 1

    for index in range(1, len(ordered)):
        if ordered[index] == ordered[index - 1] + 1:
            longest += 1
        else:
            longest = 1

    return longest
