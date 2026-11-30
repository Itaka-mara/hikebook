# === Stage 12: Постраничный вывод ===
# Project: HikeBook
from typing import List, Dict, Any


def paginate(items: List[Any], page: int, page_size: int) -> List[Any]:
    if page < 1:
        page = 1
    if page_size < 1:
        page_size = 1
    total_pages = (len(items) + page_size - 1) // page_size
    if page > total_pages:
        return []
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end]


def get_total_pages(items: List[Any], page_size: int) -> int:
    if page_size < 1:
        page_size = 1
    return (len(items) + page_size - 1) // page_size


def get_page_meta(items: List[Any], page: int, page_size: int) -> Dict[str, int]:
    page = max(page, 1)
    page_size = max(page_size, 1)
    total = len(items)
    total_pages = (total + page_size - 1) // page_size
    total_pages = max(total_pages, 1)
    start = (page - 1) * page_size
    end = start + page_size
    current = end - start
    prev_page = page - 1
    next_page = page + 1
    return {
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
        "current": current,
        "has_prev": prev_page > 0,
        "prev_page": prev_page if prev_page > 0 else None,
        "has_next": next_page <= total_pages,
        "next_page": next_page if next_page <= total_pages else None,
    }
