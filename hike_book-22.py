# === Stage 22: Ключевые метрики ===
# Project: HikeBook
from collections import defaultdict


def compute_project_metrics(hikes):
    total_distance = 0.0
    total_stops = 0
    hike_stats = []

    for hike in hikes:
        hike_distance = float(hike.get("distance", 0))
        total_distance += hike_distance
        hike_stops = len(hike.get("stops", []))
        total_stops += hike_stops

        difficulty = hike.get("difficulty", "unknown")
        hikes_with_difficulty = sum(
            1 for h in hikes if h.get("difficulty")
        )

        hike_stats.append({
            "name": hike.get("name", "unknown"),
            "region": hike.get("region", "unknown"),
            "distance": hike_distance,
            "stops": hike_stops,
            "difficulty": difficulty,
        })

    avg_distance = total_distance / len(hikes) if hikes else 0.0
    avg_stops = total_stops / len(hikes) if hikes else 0.0

    difficulty_counts = defaultdict(int)
    for hike in hikes:
        difficulty = hike.get("difficulty")
        if difficulty:
            difficulty_counts[difficulty] += 1

    metrics = {
        "total_hikes": len(hikes),
        "total_distance": round(total_distance, 2),
        "avg_distance": round(avg_distance, 2),
        "total_stops": total_stops,
        "avg_stops": round(avg_stops, 2),
        "difficulty_distribution": dict(sorted(difficulty_counts.items())),
        "hikes_with_difficulty": hikes_with_difficulty,
    }

    return metrics


def format_metrics_report(metrics):
    lines = []

    lines.append("=" * 40)
    lines.append("HikeBook — ключевые метрики проекта")
    lines.append("=" * 40)
    lines.append("")
    lines.append(f"Всего походов:        {metrics['total_hikes']}")
    lines.append(f"Общая дистанция:      {metrics['total_distance']} км")
    lines.append(f"Средняя дистанция:    {metrics['avg_distance']} км")
    lines.append(f"Всего привалов:       {metrics['total_stops']}")
    lines.append(f"Средних. привалов:    {metrics['avg_stops']}")
    lines.append("")
    lines.append("Распределение по сложности:")

    for difficulty, count in metrics["difficulty_distribution"].items():
        bar = "#" * count
        lines.append(f"  {difficulty:<10} {count:>2}  {bar}")

    lines.append("")
    lines.append("=" * 40)
    return "\n".join(lines)


def print_metrics_report(metrics):
    print(format_metrics_report(metrics))
