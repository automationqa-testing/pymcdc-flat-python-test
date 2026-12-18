"""Small calculator with compound conditions for pymcdc."""

from __future__ import annotations


def classify_score(score: int) -> str:
    if score < 0 or score > 100:
        return "out_of_range"
    if score >= 90:
        return "excellent"
    if score >= 70:
        return "good"
    if score >= 50:
        return "fair"
    return "poor"


def route_shipment(weight_kg: float, fragile: bool, express: bool) -> str:
    if weight_kg <= 0:
        return "invalid_weight"
    if fragile and express:
        return "fragile_express"
    if fragile and not express:
        return "fragile_standard"
    if not fragile and express and weight_kg > 30:
        return "heavy_express"
    if express:
        return "express"
    return "standard"


def both_positive(a: int, b: int) -> bool:
    return a > 0 and b > 0