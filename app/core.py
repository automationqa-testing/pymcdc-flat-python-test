"""Mutation-friendly logic — kept tiny so pytest baseline stays under 15s."""


def gate(a: int, b: int) -> bool:
    if a > 0 and b < 10:
        return True
    return False


def tier(score: int) -> str:
    if score >= 80:
        return "high"
    if score >= 50:
        return "mid"
    return "low"