# === Stage 10: Поиск по нескольким словам ===
# Project: HikeBook
def find_hikes(queries, hikes):
    """
    Поиск походов по нескольким ключевым словам с поддержкой исключений.

    Синтаксис запроса (разделитель - пробел):
        must1 must2 -exclude1 -exclude2
    - каждое обязательное слово должно встречаться в походе (регистронезависимо);
    - каждое исключение с префиксом "-" должно отсутствовать в походе.

    Поиск по всем полям похода: название, регион, дистанция, сложность.
    Возвращает список названий подходящих походов.
    """
    must_words = []
    exclude_words = []
    for token in queries.split():
        if token.startswith("-"):
            exclude_words.append(token[1:].lower())
        else:
            must_words.append(token.lower())

    results = []
    for hike in hikes:
        haystack = " ".join(str(hike.get(field, "")) for field in
                            ("name", "region", "distance", "difficulty")).lower()
        if not all(word in haystack for word in must_words):
            continue
        if any(word in haystack for word in exclude_words):
            continue
        results.append(hike["name"])
    return results


if __name__ == "__main__":
    demo = [
        {"name": "Алтай", "region": "Алтайский край", "distance": 25,
         "difficulty": "Средняя"},
        {"name": "Кавказ", "region": "Краснодарский край", "distance": 40,
         "difficulty": "Сложная"},
        {"name": "Карелия", "region": "Карелия", "distance": 15,
         "difficulty": "Лёгкая"},
    ]
    print(find_hikes("алтай -сложная", demo))
    print(find_hikes("край средняя", demo))
    print(find_hikes("алтай кавказ", demo))
