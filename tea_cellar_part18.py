# === Stage 18: Скользящее среднее ===
# Project: TeaCellar
import statistics


def moving_average(values, window):
    if window <= 0:
        raise ValueError("Окно скользящего среднего должно быть положительным")
    averages = []
    for i in range(len(values) - window + 1):
        slice_values = values[i:i + window]
        averages.append(statistics.fmean(slice_values))
    return averages


def trailing_average(values, window):
    if window <= 0:
        raise ValueError("Окно скользящего среднего должно быть положительным")
    if len(values) < window:
        raise ValueError("Недостаточно данных для расчёта скользящего среднего")
    slice_values = values[-window:]
    return statistics.fmean(slice_values)


def average_at_point(values, index, window):
    if index < 0 or index >= len(values):
        raise IndexError("Индекс вне диапазона данных")
    if window <= 0:
        raise ValueError("Окно скользящего среднего должно быть положительным")
    upper = min(index + 1, len(values))
    lower = max(index - window + 1, 0)
    slice_values = values[lower:upper]
    return statistics.fmean(slice_values)


def average_around_point(values, index, window):
    if index < 0 or index >= len(values):
        raise IndexError("Индекс вне диапазона данных")
    if window <= 0:
        raise ValueError("Окно скользящего среднего должно быть положительным")
    lower = max(index - window + 1, 0)
    upper = min(index + window + 1, len(values))
    slice_values = values[lower:upper]
    return statistics.fmean(slice_values)


def average_by_condition(items, key_func, window):
    values = [item[key_func(item)] for item in items]
    return moving_average(values, window)
