from app.core import gate, tier


def test_gate() -> None:
    assert gate(1, 2)
    assert not gate(0, 2)
    assert not gate(1, 99)


def test_tier() -> None:
    assert tier(90) == "high"
    assert tier(60) == "mid"
    assert tier(10) == "low"