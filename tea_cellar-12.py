# === Stage 12: Постраничный вывод ===
# Project: TeaCellar
def paginate(items, page, per_page):
    if per_page <= 0:
        per_page = 1
    if page < 1:
        page = 1
    total_pages = (len(items) + per_page - 1) // per_page
    if page > total_pages:
        page = total_pages
    start = (page - 1) * per_page
    end = start + per_page
    return items[start:end], total_pages
