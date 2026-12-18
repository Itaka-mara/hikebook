# === Stage 19: Сравнение периодов ===
# Project: HikeBook
import datetime


def compare_periods(trips_a, trips_b, key="total_distance"):
    """Сравнить два набора походов по ключевому показателю.

    Возвращает словарь с результатами сравнения.
    """
    stats_a = _aggregate(trips_a, key)
    stats_b = _aggregate(trips_b, key)
    return _build_report(stats_a, stats_b, key)


def _aggregate(trips, key):
    """Собрать статистику по набору походов."""
    result = {
        "count": len(trips),
        "key": key,
        "sum": 0,
        "max": None,
        "min": None,
        "avg": 0.0,
        "first_date": None,
        "last_date": None,
    }
    if not trips:
        return result

    for trip in trips:
        value = trip.get(key)
        result["sum"] += value
        if result["max"] is None or value > result["max"]:
            result["max"] = value
        if result["min"] is None or value < result["min"]:
            result["min"] = value
        if result["first_date"] is None or trip["date"] < result["first_date"]:
            result["first_date"] = trip["date"]
        if result["last_date"] is None or trip["date"] > result["last_date"]:
            result["last_date"] = trip["last_date"]
    avg = result["sum"] / len(trips)
    result["avg"] = avg
    return result


def _build_report(stats_a, stats_b, key):
    """Сформировать итоговый отчёт сравнения."""
    report = {
        "key": key,
        "a": stats_a,
        "b": stats_b,
    }
    if stats_a["count"] == 0 and stats_b["count"] == 0:
        report["result"] = "equal"
        report["message"] = "Оба периода пусты"
    elif stats_a["count"] == 0:
        report["result"] = "b_greater"
        report["message"] = "Период A пуст"
    elif stats_b["count"] == 0:
        report["result"] = "a_greater"
        report["message"] = "Период B пуст"
    else:
        if stats_a[key] == stats_b[key]:
            report["result"] = "equal"
            report["message"] = "Показатели A и B равны"
        elif stats_a[key] > stats_b[key]:
            report["result"] = "a_greater"
            report["message"] = "Показатель A больше показателя B"
        else:
            report["result"] = "b_greater"
            report["message"] = "Показатель B больше показателя A"
    return report
