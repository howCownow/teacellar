# === Stage 13: Массовое обновление ===
# Project: TeaCellar
def preview_changes(teas, predicate, field, new_value):
    """Предварительный просмотр массового обновления по условию."""
    affected = []
    for tea in teas:
        if predicate(tea):
            affected.append({
                'name': tea['name'],
                'old': tea.get(field),
                'new': new_value,
            })
    return affected


def apply_mass_update(teas, predicate, field, new_value):
    """Массовое обновление поля у всех «чай» подходящих по условию."""
    for tea in teas:
        if predicate(tea):
            tea[field] = new_value
    return len(teas)


if __name__ == '__main__':
    cellar = [
        {'name': 'Гуань Инь', 'type': 'oolong', 'harvest': 2021, 'stock': 1200},
        {'name': 'Улун Дун Дин', 'type': 'oolong', 'harvest': 2022, 'stock': 800},
        {'name': 'Лун Цзинь', 'type': 'green', 'harvest': 2020, 'stock': 500},
        {'name': 'Пуэр Шу', 'type': 'puer', 'harvest': 2019, 'stock': 2000},
    ]

    print('=== Предварительный просмотр ===')
    old_year = 2021
    new_year = 2023
    affected = preview_changes(
        cellar,
        lambda tea: tea['harvest'] == old_year,
        'harvest',
        new_year,
    )
    for change in affected:
        print(f"  {change['name']}: {change['old']} -> {change['new']}")

    if affected:
        print(f'  затронутых: {len(affected)}')

    print('\n=== Применение обновления ===')
    count = apply_mass_update(
        cellar,
        lambda tea: tea['harvest'] == old_year,
        'harvest',
        new_year,
    )
    print(f'  обновлено: {count} сортов')

    print('\n=== Итог коллекции ===')
    for tea in cellar:
        print(f"  {tea['name']}: {tea['harvest']} г={tea['stock']}")

    print('\n=== Пример: пересмотр типов ===')
    affected2 = preview_changes(
        cellar,
        lambda tea: tea['type'] == 'green',
        'type',
        'green_aged',
    )
    for change in affected2:
        print(f"  {change['name']}: {change['old']} -> {change['new']}")

    print('\n=== Пример: не найдено ===')
    affected3 = preview_changes(
        cellar,
        lambda tea: tea['type'] == 'black',
        'type',
        'black_rare',
    )
    if not affected3:
        print('  обновлений не требуется')

    print('\n=== Пример: снижение остатка ===')
    affected4 = preview_changes(
        cellar,
        lambda tea: tea['stock'] > 1500,
        'stock',
        1000,
    )
    for change in affected4:
        print(f"  {change['name']}: {change['old']} -> {change['new']}")

    print('\n=== Применение: снижение остатка ===')
    count = apply_mass_update(
        cellar,
        lambda tea: tea['stock'] > 1500,
        'stock',
        1000,
    )
    print(f'  обновлено запасов: {count}')

    print('\n=== Финальная коллекция ===')
    for tea in cellar:
        print(f"  {tea['name']}: {tea['type']}, {tea['harvest']}, г={tea['stock']}")
