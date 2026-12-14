# === Stage 17: Месячный отчёт ===
# Project: TeaCellar
import calendar
from datetime import datetime


def _get_year_month(month):
    """Возвращает (год, номер месяца) с проверкой валидности."""
    if month < 1 or month > 12:
        raise ValueError("Месяц должен быть от 1 до 12")
    return datetime.now().year, month


def _format_month_name(year, month):
    return calendar.month_name[month]


def _build_month_report(collections_by_year, current_year, current_month):
    """Формирует отчёт за текущий месяц и сравнивает с предыдущим."""
    current_prefix = f"{current_year}-{current_month:02d}"
    previous_month = current_month - 1
    if previous_month < 1:
        previous_month = 12
        current_year -= 1
    previous_prefix = f"{current_year}-{previous_month:02d}"

    report = {
        "current_month": current_prefix,
        "previous_month": previous_prefix,
        "current_total_grams": 0,
        "previous_total_grams": 0,
        "current_added_grams": 0,
        "previous_added_grams": 0,
        "current_avg_daily": 0.0,
        "previous_avg_daily": 0.0,
        "current_cha_types": 0,
        "previous_cha_types": 0,
    }

    for year, collections in collections_by_year.items():
        for collection in collections:
            prefix = f"{year}-{current_month:02d}"
            if prefix in collection:
                report["current_total_grams"] += collection[prefix]
                report["current_added_grams"] += collection[prefix]
                report["current_cha_types"] += 1

            prefix = f"{year}-{previous_month:02d}"
            if prefix in collection:
                report["previous_total_grams"] += collection[prefix]
                report["previous_added_grams"] += collection[prefix]
                report["previous_cha_types"] += 1

    current_days = calendar.monthrange(current_year, current_month)[1]
    previous_days = calendar.monthrange(current_year, previous_month)[1]

    report["current_avg_daily"] = (
        report["current_added_grams"] / current_days if current_days else 0.0
    )
    report["previous_avg_daily"] = (
        report["previous_added_grams"] / previous_days if previous_days else 0.0
    )

    return report


def _compare_with_previous_month(report):
    """Сравнение текущего и предыдущего месяца."""
    diff = report["current_added_grams"] - report["previous_added_grams"]
    if report["previous_added_grams"] != 0:
        change_percent = (diff / report["previous_added_grams"]) * 100
    else:
        change_percent = float("inf") if diff > 0 else (
            float("-inf") if diff < 0 else 0.0
        )
    return {
        "grams_difference": diff,
        "percent_change": change_percent,
        "grew": diff > 0,
        "shrank": diff < 0,
        "stable": diff == 0,
    }


def _format_report_text(report, comparison):
    """Формирует читаемый текстовый отчёт."""
    lines = []
    lines.append(f"Отчёт за {_format_month_name(report['current_month'].split('-')[1]), report['current_month'].split('-')[0]}")
    lines.append("-" * 40)
    lines.append(f"Всего чая в наличии (граммов): {report['current_total_grams']}")
    lines.append(f"Добавлено за месяц (граммов): {report['current_added_grams']}")
    lines.append(f"Разновидностей чая: {report['current_cha_types']}")
    lines.append(f"Среднее добавление в день: {report['current_avg_daily']:.1f} г")
    lines.append("")
    lines.append(f"Сравнение с прошлым месяцем:")
    lines.append(f"  Изменение (граммов): {comparison['grams_difference']}")
    lines.append(f"  Процентное изменение: {comparison['percent_change']:.1f}%"
                 if comparison['percent_change'] != float('inf')
                 else f"  Процентное изменение: {'+' if comparison['grew'] else ''}∞%")
    lines.append(f"  Динамика: {'рост' if comparison['grew'] else 'падение' if comparison['shrink'] else 'без изменений'}")
    lines.append("-" * 40)
    return "\n".join(lines)


def generate_month_report(collections_by_year, month=1):
    """Генерирует месячный отчёт с суммарными показателями и сравнением."""
    current_year, current_month = _get_year_month(month)
    report = _build_month_report(collections_by_year, current_year, current_month)
    comparison = _compare_with_previous_month(report)
    return report, comparison, _format_report_text(report, comparison)
