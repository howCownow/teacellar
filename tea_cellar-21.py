# === Stage 21: Топ записей ===
# Project: TeaCellar
tea_tops.py

from collections import Counter


def top_n_by_field(records, field, n=5):
    """Вернуть топ-N записей по возрастанию значения указанной поля.

    records - последовательность объектов или кортежей,
    имеющих доступ к полю ``field``.
    Значения поля должны быть упорядочимыми (числа, строки).
    При равных значениях порядок устойчив к исходному.
    """
    if n < 0:
        raise ValueError("n должен быть неотрицательным")

    if n == 0:
        return []

    ordered = sorted(records, key=lambda rec: rec.get(field), reverse=True)
    return ordered[:n]


def top_n_values(records, field, n=5):
    """Вернуть топ-N различных значений поля с частотой их вхождения.

    Возвращает список кортежей ``(value, count)`` по убыванию
    частоты. Значения группируются, поэтому удобно для числовых
    полей (например, года сбора), где много повторов.
    """
    if n < 0:
        raise ValueError("n должен быть неотрицательным")

    if n == 0:
        return []

    counts = Counter()
    for rec in records:
        counts[rec.get(field)] += 1

    return counts.most_common(n)


def top_n_by_field_desc(records, field, n=5):
    """Топ-N записей по убыванию значения поля (альтернатива).

    Аналогичен :func:`top_n_by_field`, но сортирует по убыванию,
    так как в коллекции чая удобнее смотреть на самые дорогие
    или свежие сорта.
    """
    if n < 0:
        raise ValueError("n должен быть неотрицательным")

    if n == 0:
        return []

    ordered = sorted(records, key=lambda rec: rec.get(field), reverse=True)
    return ordered[:n]


def most_common_year(records, n=5):
    """Топ-N лет сбора по частоте среди записей."""
    return top_n_values(records, "year", n)


if __name__ == "__main__":
    teas = [
        {"name": "Sencha", "year": 2021},
        {"name": "Darjeeling", "year": 2021},
        {"name": "Gunpowder", "year": 2020},
        {"name": "Matcha", "year": 2021},
        {"name": "Oolong", "year": 2019},
    ]

    print("Записи по убыванию года:")
    for rec in top_n_by_field(teas, "year", 3):
        print(f"  {rec['name']}: {rec['year']}")

    print("Наиболее частые годы:")
    for year, count in top_n_values(teas, "year", 3):
        print(f"  {year}: {count}")
