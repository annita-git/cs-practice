from pathlib import PurePosixPath


def count_by_extension(paths: list[str]) -> dict[str, int]:
    """Подсчитывает количество файлов каждого расширения (в нижнем регистре, без точки)."""
    counts: dict[str, int] = {}
    for raw_path in paths:
        # PurePosixPath корректно выделяет имя файла даже если путь передан со слэшами '/'
        suffix = PurePosixPath(raw_path).suffix
        ext = suffix[1:].lower() if suffix else ""
        counts[ext] = counts.get(ext, 0) + 1
    return counts
