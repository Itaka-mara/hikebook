# === Stage 18: Прогноз сроков ===
# Project: HikeBook
from datetime import date, timedelta


def forecast_windows(hike, previous_intervals):
    """Прогноз ближайших сроков проведения похода.

    На основе предыдущих интервалов (список кортежей (дата_начала, дата_конца))
    строит прогноз будущих сроков, сдвигая предыдущие окна на характерный
    период между сезонами похода.

    hike: объект с полями title, region.
    previous_intervals: список кортежей (date, date).
    Возвращает список кортежей (date, date) будущих окон.
    """
    if not previous_intervals:
        return []

    starts = [i[0] for i in previous_intervals]
    ends = [i[1] for i in previous_intervals]

    if not all(s <= e for s, e in zip(starts, ends)):
        raise ValueError("Предыдущие интервалы должны быть корректными")

    base_start = min(starts)
    base_end = max(ends)

    gaps = []
    for i in range(1, len(starts)):
        gap = (starts[i] - starts[i - 1]).days
        gaps.append(gap)
    gap = max(gaps) if gaps else 30

    forecast = []
    for offset in range(1, 4):
        new_start = base_start + timedelta(days=gap * offset)
        new_end = base_end + timedelta(days=gap * offset)
        forecast.append((new_start, new_end))

    return forecast


class HikeForecast:
    def __init__(self, hike, previous_intervals):
        self.hike = hike
        self.previous_intervals = previous_intervals
        self.forecast = forecast_windows(hike, previous_intervals)

    def latest_window(self):
        return self.forecast[-1] if self.forecast else None

    def __str__(self):
        if not self.forecast:
            return f"Прогноз для похода '{self.hike.title}': данных о прошлых сезонах нет"
        start, end = self.forecast[-1]
        return (
            f"Прогноз для похода '{self.hike.title}' ({self.hike.region}): "
            f"ожидаемый срок — {start} по {end}"
        )
