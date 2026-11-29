# === Stage 11: Теги ===
# Project: HikeBook
class TagManager:
    def __init__(self):
        self._tags = set()

    def add(self, tag):
        tag = tag.strip().lower()
        if not tag:
            return False
        self._tags.add(tag)
        return True

    def remove(self, tag):
        tag = tag.strip().lower()
        return self._tags.discard(tag)

    def find(self, tag):
        tag = tag.strip().lower()
        return tag in self._tags

    def all(self):
        return sorted(self._tags)


class Hike:
    def __init__(self, name, region, distance, difficulty):
        self.name = name
        self.region = region
        self.distance = distance
        self.difficulty = difficulty
        self.tags = TagManager()

    def tag(self, tag):
        return self.tags.add(tag)

    def untag(self, tag):
        return self.tags.remove(tag)

    def has_tag(self, tag):
        return self.tags.find(tag)
