# === Stage 17: Аномальные значения ===
# Project: HikeBook
from typing import List, Tuple

Anomaly = Tuple[int, str]


def mean(values: List[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def standard_deviation(values: List[float]) -> float:
    if len(values) < 2:
        return 0.0
    m = mean(values)
    variance = sum((x - m) ** 2 for x in values) / len(values)
    return variance ** 0.5


def detect_anomalies(records: List[dict], field: str,
                     k: float = 3.0) -> List[Anomaly]:
    field_values = [float(r[field]) for r in records if field in r]
    if len(field_values) < 2:
        return []
    mu = mean(field_values)
    sigma = standard_deviation(field_values)
    if sigma == 0:
        return []
    threshold = mu + k * sigma
    anomalies = []
    for record in records:
        if field not in record:
            continue
        value = float(record[field])
        if value > threshold:
            anomalies.append((value, f'{record.get("name", "unknown")}'))
    return anomalies
