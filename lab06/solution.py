from pathlib import PurePosixPath


def count_by_extension(paths):
    counts: dict[str, int] = {}
    for raw_path in paths:
        suffix = PurePosixPath(raw_path).suffix
        ext = suffix[1:].lower() if suffix else ""
        counts[ext] = counts.get(ext, 0) + 1
    return counts

def deepest_path(paths):
    if not paths:
        return ""
    return min(paths, key=lambda p: (-p.count("/"), p))


def human_size(n_bytes):
    units = ["Б", "КБ", "МБ", "ГБ", "ТБ"]
    size = float(n_bytes)
    unit_idx = 0
    while size >= 1024 and unit_idx < len(units) - 1:
        size /= 1024
        unit_idx += 1
    if unit_idx == 0:
        return f"{int(size)} {units[0]}"
    return f"{size:.1f} {units[unit_idx]}"