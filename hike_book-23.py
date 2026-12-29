# === Stage 23: Рекомендации ===
# Project: HikeBook
def recommend_next_action(hikes: list, gear: list, avg_speed: float = 3.0) -> str:
    """Формирует рекомендацию следующего действия на основе данных дневника.

    Анализирует пройденные походы, доступное снаряжение и средний темп,
    чтобы подсказать, что стоит сделать в ближайшем походе.
    """
    if not hikes:
        return "Начни с короткого маршрута для разминки."

    total_distance = sum(float(h.get("distance", 0)) for h in hikes)
    total_difficulty = sum(int(h.get("difficulty", 1)) for h in hikes)
    regions = {h.get("region") for h in hikes}
    covered_difficulties = {int(h.get("difficulty", 1)) for h in hikes if h.get("difficulty")}

    if not gear:
        return "Собери базовое снаряжение перед выходом на маршрут."
    if regions and len(regions) <= 1:
        return "Попробуй новый регион, пока не был ни в одном из них."
    if total_distance < 10:
        return "Дистанция пока невелика — увеличивай сложность постепенно."

    max_difficulty = max(covered_difficulties) if covered_difficulties else 1
    if max_difficulty >= 5:
        return "Вы уже освоили высокую сложность — ищите специализированные маршруты."

    return f"Рекомендую маршрут сложности {max_difficulty + 1} с темпом ~{round(avg_speed, 1)} км/ч."
