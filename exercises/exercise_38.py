"""Practice exercise 38 (2025-10-26)."""


def transform(values: list[int]) -> list[int]:
    return [v * 5 for v in values if v >= 0]


def summary(values: list[int]) -> dict[str, int]:
    out = transform(values)
    return {"count": len(out), "total": sum(out)}
