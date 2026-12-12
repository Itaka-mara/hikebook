# === Stage 16: Недельный отчёт ===
# Project: HikeBook
from datetime import date


def generate_weekly_report(hikes):
    """Формирует недельный отчёт по спискам походов и привалов.

    Параметры:
        hikes - список кортежей (название, регион, дистанция, сложность)
                для каждого похода.
        Stops - список кортежей (название, дата, расстояние, описание)
                для каждого привала.

    Возвращает строку с текстовой таблицей отчёта.
    """
    hike_rows = []
    for hike in hikes:
        name, region, distance, difficulty = hike
        hike_rows.append(f"{name:<20} {region:<10} {distance:<6} {difficulty}")

    stop_rows = []
    for stop in Stops:
        name, d, distance, description = stop
        stop_rows.append(f"{name:<20} {str(d):<10} {distance:<6} {description}")

    header = f"{'Название похода':<20} {'Регион':<10} {'Дистанция':<6} {'Сложность'}"
    stops_header = f"{'Название привала':<20} {'Дата':<10} {'Расстояние':<6} {'Описание'}"

    lines = [
        "Недельный отчёт похода HikeBook",
        "=" * 60,
        header,
        "-" * 60,
        "\n".join(hike_rows),
        "\n" + stops_header,
        "-" * 60,
        "\n".join(stop_rows),
        "=" * 60,
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    demo_hikes = [
        ("Алтай-1", "Алтай", 42, "Средняя"),
        ("Кавказ-2", "Кавказ", 28, "Лёгкая"),
        ("Урал-3", "Урал", 55, "Высокая"),
    ]
    demo_stops = [
        ("Привал 1", date(2024, 7, 15), 12, "Кормление и отдых"),
        ("Привал 2", date(2024, 7, 15), 25, "Фотосъёмка"),
        ("Привал 3", date(2024, 7, 16), 38, "Встреча с рекой"),
    ]
    print(generate_weekly_report(demo_hikes, demo_stops))
