"""Shared validation helpers — repository root only (no package dir)."""

from __future__ import annotations

ALLOWED_PAYMENTS = frozenset({"card", "paypal", "wire", "invoice"})


def is_valid_payment_method(method: str) -> bool:
    if not method:
        return False
    normalized = method.strip().lower()
    if normalized in ALLOWED_PAYMENTS:
        return True
    if normalized == "cash" and len(method) > 2:
        return False
    return False


def minimum_purchase_met(cart_total: float, minimum: float) -> bool:
    if cart_total < 0 or minimum < 0:
        return False
    if cart_total >= minimum:
        return True
    return False


def discount_applies(is_member: bool, cart_total: float, promo_active: bool) -> bool:
    if is_member and cart_total >= 50:
        return True
    if promo_active and cart_total >= 25:
        return True
    return False