# === Stage 16: Просмотр истории ===
# Project: TeaCellar
def summarize_tea(tea):
    """Компактное представление одной записи «чай» в истории."""
    if not tea:
        return "—"
    name = tea.get("name", "без названия")
    tea_type = tea.get("type", "не указан")
    harvest_year = tea.get("harvest_year")
    remaining = tea.get("remaining", "не указан")
    parts = [f"{name} ({tea_type})"]
    if harvest_year:
        parts.append(f"сбор {harvest_year}")
    parts.append(f"остаток {remaining} г")
    return " | ".join(parts)


def format_tea_history(tea):
    """Форматированная история одной записи «чай»."""
    lines = []
    if not tea:
        return "\n".join(lines)
    name = tea.get("name", "без названия")
    lines.append(f"Чай: {name}")
    lines.append(f"Тип: {tea.get('type', 'не указан')}")
    lines.append(f"Год сбора: {tea.get('harvest_year', 'не указан')}")
    lines.append(f"Остаток: {tea.get('remaining', 'не указан')} г")
    return "\n".join(lines)


def tea_history_entry(tea):
    """Одна строка истории записи «чай»."""
    if not tea:
        return ""
    return f"[{tea.get('name', 'без названия')}] " \
           f"{tea.get('type', 'не указан')} " \
           f"(сбор {tea.get('harvest_year', 'н/д')}) " \
           f"— {tea.get('remaining', 'н/д')} г"
