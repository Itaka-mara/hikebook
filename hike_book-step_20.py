# === Stage 20: Время в пути ===
# Project: HikeBook
def estimate_hike_time(distance_km, elevation_gain_m):
    """
    Оценка времени в пути по дистанции (км) и набору высоты (м).

    Используется упрощённая модель:
    - ходьба по ровной местности: 5 км/ч
    - ходьба с набором высоты: 3 км/ч
    - дополнительный час на каждые 1000 м набора высоты (по правилу 1:1000)
    """
    if distance_km <= 0:
        return 0.0

    flat_speed = 5.0
    climb_speed = 3.0
    base_hours = distance_km / climb_speed

    hours_per_1000m = 1.0
    elevation_hours = (elevation_gain_m / 1000.0) * hours_per_1000m

    total_hours = base_hours + elevation_hours
    return total_hours


def format_time(hours):
    """Форматирование времени в строку вида '2 ч 30 мин'."""
    if hours <= 0:
        return "0 мин"

    total_minutes = int(round(hours * 60))
    hours_part = total_minutes // 60
    minutes_part = total_minutes % 60

    if hours_part == 0:
        return f"{minutes_part} мин"
    elif minutes_part == 0:
        return f"{hours_part} ч"
    else:
        return f"{hours_part} ч {minutes_part} мин"
