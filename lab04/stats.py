import math


def parse_record(line: str) -> dict:
    """Разбирает строку 'город;температура;дата' в словарь. Негодная строка — ValueError."""
    parts = line.split(";")
    if len(parts) != 3:
        raise ValueError(f"Ожидалось 3 поля, получено {len(parts)}")

    city = parts[0].strip()
    temp_str = parts[1].strip()
    date = parts[2].strip()

    if not city or not date:
        raise ValueError("Город и дата не могут быть пустыми")

    try:
        temp = float(temp_str)
    except ValueError as exc:
        raise ValueError(f"Некорректное значение температуры: '{temp_str}'") from exc

    if not math.isfinite(temp):
        raise ValueError(f"Температура должна быть конечным числом: '{temp_str}'")

    return {"city": city, "temp": temp, "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    records = []
    for line in lines:
        if not line.strip():
            continue
        try:
            record = parse_record(line)
            records.append(record)
        except ValueError:
            continue
    return records


def average_by_city(records: list[dict]) -> dict:
    totals = {}
    counts = {}
    for rec in records:
        city = rec["city"]
        totals[city] = totals.get(city, 0.0) + rec["temp"]
        counts[city] = counts.get(city, 0) + 1

    return {city: round(totals[city] / counts[city], 1) for city in totals}


def warmest_city(records: list[dict]) -> str:
    if not records:
        return ""

    averages = average_by_city(records)
    # Сортируем по убыванию температуры (-avg), а при равенстве — по алфавиту (city)
    return min(averages.keys(), key=lambda city: (-averages[city], city))
