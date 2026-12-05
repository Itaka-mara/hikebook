# === Stage 14: Избранное ===
# Project: HikeBook
from dataclasses import dataclass, field
from typing import Dict, Set, List


@dataclass
class Hike:
    name: str
    region: str
    distance: float
    difficulty: str

    is_favorite: bool = False


class FavoriteManager:
    def __init__(self):
        self._favorites: Set[str] = set()

    def add_favorite(self, hike: Hike) -> None:
        hike.is_favorite = True
        self._favorites.add(hike.name)

    def remove_favorite(self, hike: Hike) -> None:
        hike.is_favorite = False
        self._favorites.discard(hike.name)

    def is_favorite(self, hike: Hike) -> bool:
        return hike.is_favorite

    def favorites(self, hikes: List[Hike]) -> List[Hike]:
        return [h for h in hikes if h.is_favorite]


def collect_favorites(hikes: List[Hike]) -> List[Hike]:
    return sorted(
        (h for h in hikes if h.is_favorite),
        key=lambda h: h.name,
    )


def toggle_favorite(hikes: List[Hike], index: int) -> Hike:
    hike = hikes[index]
    hike.is_favorite = not hike.is_favorite
    return hike


if __name__ == "__main__":
    hikes = [
        Hike("Alps Traverse", "Europe", 25.0, "hard"),
        Hike("Cascade Loop", "North America", 12.0, "easy"),
        Hike("Desert Ridge", "Middle East", 40.0, "hard"),
    ]

    FavoriteManager().add_favorite(hikes[0])
    FavoriteManager().add_favorite(hikes[2])

    for h in collect_favorites(hikes):
        print(f"{h.name} [{h.region}, {h.distance} km, {h.difficulty}]")
