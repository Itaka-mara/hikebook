# === Stage 24: Сериализация ===
# Project: HikeBook
from __future__ import annotations

from datetime import date
from typing import Any, Dict


FORMAT_VERSION = 1


def serialize_hike(hike: Dict[str, Any]) -> Dict[str, Any]:
    payload = {
        "version": FORMAT_VERSION,
        "hike": {
            "name": hike.get("name"),
            "region": hike.get("region"),
            "distance_km": hike.get("distance_km"),
            "difficulty": hike.get("difficulty"),
            "start_date": hike.get("start_date"),
        },
    }
    if hike.get("resupply"):
        payload["hike"]["resupply"] = serialize_resupply(hike["resupply"])
    return payload


def serialize_resupply(resupply: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "name": resupply.get("name"),
        "distance_km": resupply.get("distance_km"),
        "description": resupply.get("description"),
    }


def deserialize_hike(data: Dict[str, Any]) -> Dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("Неверный формат данных похода")
    check_format_version(data)
    hike = {
        "name": data["hike"]["name"],
        "region": data["hike"]["region"],
        "distance_km": data["hike"]["distance_km"],
        "difficulty": data["hike"]["difficulty"],
        "start_date": data["hike"]["start_date"],
    }
    resupply = data["hike"].get("resupply")
    if resupply:
        hike["resupply"] = deserialize_resupply(resupply)
    return hike


def deserialize_resupply(data: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "name": data["name"],
        "distance_km": data["distance_km"],
        "description": data["description"],
    }


def check_format_version(data: Dict[str, Any]) -> None:
    version = data.get("version")
    if version != FORMAT_VERSION:
        raise ValueError(f"Неподдерживаемая версия формата: {version}")


hike = {
    "version": FORMAT_VERSION,
    "hike": {
        "name": "Храмовый ход",
        "region": "Алтай",
        "distance_km": 45,
        "difficulty": "средняя",
        "start_date": "2024-06-15",
        "resupply": {
            "name": "Долина",
            "distance_km": 20,
            "description": "Плотина",
        },
    },
}


print(serialize_hike(hike))
print(deserialize_hike(serialize_hike(hike)))
