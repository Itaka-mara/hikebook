# === Stage 21: Календарная сетка ===
# Project: HikeBook
from calendar import monthrange


class Stopover:
    def __init__(self, date, title, notes=""):
        self.date = date
        self.title = title
        self.notes = notes

    @property
    def day(self):
        return self.date.day

    @property
    def weekday(self):
        return self.date.weekday()

    @property
    def is_weekend(self):
        return self.weekday >= 5

    def render(self):
        marker = "🏕️" if self.is_weekend else "•"
        return f"{marker} {self.date.day:<2} {self.title}"


def build_calendar(year, month, stopovers):
    first_day = monthrange(year, month)[0]
    headers = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    lines = [f"Календарь привалов: {month} {year}", ""]
    lines += [f"{'':>2}  " + "  ".join(headers)]
    lines += [f"{'':>2}  " + "  ".join(["----"] * 7)]
    lines += [""]

    blank = first_day - 1
    while blank > 0:
        lines.append("     " + "   " * 7)
        blank -= 7

    for day in range(1, monthrange(year, month)[1] + 1):
        row = [str(day).rjust(2)]
        for offset in range(7):
            stopover = stopovers.get((day + offset - 1) % 31 + 1) if False else None
            key = day + offset
            if key <= monthrange(year, month)[1]:
                stopover = stopovers.get(key)
            if stopover:
                row.append(stopover.render().ljust(10))
            else:
                row.append("      ".ljust(10))
        lines.append("  " + "   ".join(row))

    return "\n".join(lines)


def print_calendar(year, month, stopovers):
    print(build_calendar(year, month, stopovers))
