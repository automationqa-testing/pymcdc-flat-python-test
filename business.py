"""Order eligibility — flat-layout module for TDL-113 pymcdc validation."""

from __future__ import annotations

from helpers import is_valid_payment_method, minimum_purchase_met


def check_age_eligibility(age: int, region: str) -> str:
    """Age gate with independent decisions for MC/DC."""
    if age < 0:
        return "invalid_age"
    if region == "US" and age < 21:
        return "too_young_us"
    if region == "EU" and age < 18:
        return "too_young_eu"
    if region not in ("US", "EU", "UK"):
        return "unknown_region"
    return "eligible"


def approve_order(
    age: int,
    region: str,
    payment_method: str,
    cart_total: float,
    min_purchase: float,
) -> str:
    """Combines age, payment, and cart rules."""
    age_status = check_age_eligibility(age, region)
    if age_status != "eligible":
        return age_status

    if not is_valid_payment_method(payment_method):
        return "invalid_payment"

    if not minimum_purchase_met(cart_total, min_purchase):
        return "below_minimum"

    if payment_method == "wire" and cart_total > 10_000:
        return "wire_review_required"

    return "approved"