# === Stage 9: Текстовый поиск ===
# Project: HikeBook
import re


def highlight_matches(text: str, pattern: str) -> str:
    """Подсвечивает все вхождения pattern в text, не учитывая регистр.

    Возвращает строку, в которой совпадения обведены в двойные кавычки.
    """
    if not text or not pattern:
        return text

    def _replace(match: re.Match) -> str:
        return f'"{match.group(0)}"'

    return re.sub(re.compile(pattern, re.IGNORECASE), _replace, text)


def search_hikes(hikes: list, query: str) -> list:
    """Возвращает список походов, у которых в каком-то текстовом поле
    встречается query (регистронезависимо).

    Каждый поход дополняется полем "matches" — строкой с подсветкой
    совпадений для строки вывода.
    """
    text_fields = ("name", "region")

    def _matches(hike: dict) -> bool:
        return any(query in str(hike[field]) for field in text_fields)

    result = []
    for hike in hikes:
        if _matches(hike):
            highlighted = []
            for field in ("name", "region"):
                value = hike.get(field, "")
                highlighted.append(f'{field}={highlight_matches(value, query)}')
            hike["matches"] = " ".join(highlighted)
        result.append(hike)

    return result


if __name__ == "__main__":
    sample = [
        {"name": "Кара-Колтай", "region": "Кыргызстан", "distance": 20, "difficulty": "высокая"},
        {"name": "Хибины", "region": "Мурманская обл.", "distance": 15, "difficulty": "средняя"},
    ]

    for hike in search_hikes(sample, "х"):
        print(f'{hike["name"]} | {hike["region"]} | {hike["matches"]}')
