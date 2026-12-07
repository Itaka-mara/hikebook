# === Stage 15: Смена статуса ===
# Project: HikeBook
ALLOWED_TRANSITIONS = {
    "planned": {"started", "cancelled", "aborted"},
    "started": {"aborted", "finished", "cancelled"},
    "aborted": {"cancelled"},
    "finished": set(),
    "cancelled": set(),
}

REASON_FOR_PLANNED_TO_STARTED = "поход начат"
REASON_FOR_STARTED_TO_FINISHED = "поход завершен"
REASON_FOR_STARTED_TO_ABORTED = "поход прерван"
REASON_FOR_ABORTED_TO_CANCELLED = "поход отменен"
REASON_FOR_CANCELLED_TO_FINISHED = "поход завершён после отмены"
REASON_FOR_CANCELLED_TO_ABORTED = "поход прерван после отмены"


class InvalidTransitionError(Exception):
    def __init__(self, from_status, to_status):
        self.from_status = from_status
        self.to_status = to_status
        super().__init__(
            f"нельзя перейти из статуса '{from_status}' в '{to_status}'"
        )


class Hike:
    def __init__(self, name, region, distance, difficulty, status="planned"):
        self.name = name
        self.region = region
        self.distance = distance
        self.difficulty = difficulty
        self.status = status
        self.reasons = []

    def change_status(self, new_status, reason=None):
        if new_status not in ALLOWED_TRANSITIONS.get(self.status, set()):
            raise InvalidTransitionError(self.status, new_status)
        if reason and not reason.strip():
            raise ValueError("причина не может быть пустой")
        self.status = new_status
        if reason:
            self.reasons.append(reason)
        return self.status
