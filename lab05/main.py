import sys
from pathlib import Path
from logstats import count_levels, format_report, top_errors


def main():
    base_dir = Path(__file__).resolve().parent
    filename = sys.stdin.readline().strip()
    if not filename:
        return

    log_path = Path(filename)
    if not log_path.is_absolute():
        candidate = base_dir / log_path
        if candidate.exists():
            log_path = candidate

    with open(log_path, encoding="utf-8") as log_file:
        counts = count_levels(log_file)

    with open(log_path, encoding="utf-8") as log_file:
        errors = top_errors(log_file, 3)

    total_parsed = sum(counts.values())
    error_count = counts.get("ERROR", 0)
    broken_count = counts.get("BROKEN", 0)

    print(total_parsed)
    print(error_count)
    print(broken_count)

    report_text = format_report(counts, errors)
    report_path = base_dir / "report.txt"
    with open(report_path, "w", encoding="utf-8") as report_file:
        report_file.write(report_text)


main()
