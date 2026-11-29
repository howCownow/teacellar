# === Stage 11: Группировка ===
# Project: TeaCellar
def group_by_type(teas):
    """Группирует список чаетей по полю 'тип' и считает количество в каждой группе."""
    groups = {}
    for tea in teas:
        tea_type = tea['type']
        groups.setdefault(tea_type, []).append(tea)
    return groups


def count_by_type(teas):
    """Возвращает словарь {тип: количество чаетей этого типа}."""
    counts = {}
    for tea in teas:
        tea_type = tea['type']
        counts[tea_type] = counts.get(tea_type, 0) + 1
    return counts


def summarize(teas):
    """Формирует сводку: для каждого типа — список названий и общее количество граммов."""
    summary = {}
    for tea in teas:
        tea_type = tea['type']
        if tea_type not in summary:
            summary[tea_type] = {'name': [], 'grams': 0}
        summary[tea_type]['name'].append(tea['name'])
        summary[tea_type]['grams'] += tea.get('grams', 0)
    return summary


if __name__ == '__main__':
    sample = [
        {'name': 'Улун', 'type': 'oolong', 'year': 2021, 'grams': 120},
        {'name': 'Пуэр', 'type': 'puerh', 'year': 2020, 'grams': 200},
        {'name': 'Грин', 'type': 'green', 'year': 2022, 'grams': 80},
        {'name': 'Чёрный', 'type': 'black', 'year': 2019, 'grams': 300},
        {'name': 'Улун', 'type': 'oolong', 'year': 2021, 'grams': 50},
    ]
    print('Группы:', group_by_type(sample))
    print('Количество по типам:', count_by_type(sample))
    print('Сводка:', summarize(sample))
