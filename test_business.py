"""Pytest suite for flat-layout modules (not the only pymcdc discovery targets)."""

from __future__ import annotations

import business
import calculator
import helpers


def test_age_eligible_us_adult() -> None:
    assert business.check_age_eligibility(25, "US") == "eligible"


def test_order_approved() -> None:
    assert (
        business.approve_order(30, "UK", "card", 120.0, 50.0) == "approved"
    )


def test_payment_helper() -> None:
    assert helpers.is_valid_payment_method("card") is True
    assert helpers.is_valid_payment_method("") is False


def test_calculator_score() -> None:
    assert calculator.classify_score(95) == "excellent"
    assert calculator.both_positive(2, 3) is True