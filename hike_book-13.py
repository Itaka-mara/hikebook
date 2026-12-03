# === Stage 13: Массовое обновление ===
# Project: HikeBook
from typing import Callable, Iterable, Optional


class Hike:
    def __init__(self, name, region, distance, difficulty):
        self.name = name
        self.region = region
        self.distance = distance
        self.difficulty = difficulty

    def update(self, **changes):
        for key, value in changes.items():
            setattr(self, key, value)


class BatchUpdater:
    def __init__(self, hikes: Iterable[Hike]):
        self._hikes = list(hikes)

    def _match(self, predicate: Callable[[Hike], bool]) -> list[Hike]:
        return [hike for hike in self._hikes if predicate(hike)]

    def preview(self, predicate: Callable[[Hike], bool], changes: dict) -> list[dict]:
        affected = self._match(predicate)
        return [
            {
                "name": hike.name,
                "changes": {key: (getattr(hike, key), changes[key]) for key in changes},
            }
            for hike in affected
        ]

    def apply(self, predicate: Callable[[Hike], bool], changes: dict) -> int:
        affected = self._match(predicate)
        for hike in affected:
            hike.update(**changes)
        return len(affected)


def find_by_region(hikes: Iterable[Hike], region: str) -> Callable[[Hike], bool]:
    return lambda hike: hike.region == region


def find_by_difficulty(hikes: Iterable[Hike], difficulty: str) -> Callable[[Hike], bool]:
    return lambda hike: hike.difficulty == difficulty


def find_by_name_contains(hikes: Iterable[Hike], needle: str) -> Callable[[Hike], bool]:
    return lambda hike: needle in hike.name


if __name__ == "__main__":
    sample = [
        Hike("Ледяной перевал", "Алтай", 42, "сложный"),
        Hike("Лесная поляна", "Карелия", 15, "лёгкий"),
        Hike("Горячие источники", "Камчатка", 28, "средний"),
    ]

    updater = BatchUpdater(sample)

    print("Превью изменений:")
    for result in updater.preview(
        lambda hike: hike.region == "Алтай" or hike.region == "Камчатка",
        {"distance": 100, "difficulty": "экстремальный"},
    ):
        print(result)

    print("Применено обновлений:")
    print(updater.apply(lambda hike: hike.region == "Алтай", {"distance": 50, "difficulty": "средний"}))
