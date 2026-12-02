def parse_record(line: str) -> dict:
    city, temp, date = line.split(";")
    return {"city": city, "temp": float(temp), "date": date}


def read_valid(lines: list[str]) -> list[dict]:
    return [parse_record(line) for line in lines if line.strip()]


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
    return min(averages.keys(), key=lambda city: (-averages[city], city))
