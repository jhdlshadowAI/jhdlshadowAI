"""Transparent, sample-relative market regime labels."""
from __future__ import annotations

import pandas as pd

REGIME_NAMES = {
    "calm_trend": "Calm trend",
    "volatile_trend": "Volatile trend",
    "calm_range": "Calm range",
    "volatile_range": "Volatile range",
}


def classify_regimes(features: pd.DataFrame) -> pd.DataFrame:
    """Classify rows using median volatility and trend-score thresholds.

    Thresholds are calculated over the supplied sample. For live or
    point-in-time research, use thresholds fitted only on past observations.
    """
    required = {"realized_volatility", "trend_score"}
    missing = required.difference(features.columns)
    if missing:
        raise ValueError(f"missing required columns: {sorted(missing)}")

    result = features.copy()
    valid = result[["realized_volatility", "trend_score"]].dropna()

    result["regime"] = pd.Series(pd.NA, index=result.index, dtype="string")
    result["regime_name"] = pd.Series(pd.NA, index=result.index, dtype="string")

    if valid.empty:
        return result

    volatility_cutoff = valid["realized_volatility"].median()
    trend_cutoff = valid["trend_score"].median()

    high_vol = result["realized_volatility"] > volatility_cutoff
    high_trend = result["trend_score"] > trend_cutoff
    mask = result["realized_volatility"].notna() & result["trend_score"].notna()

    conditions = [
        mask & high_trend & ~high_vol,
        mask & high_trend & high_vol,
        mask & ~high_trend & ~high_vol,
        mask & ~high_trend & high_vol,
    ]
    labels = [
        "calm_trend",
        "volatile_trend",
        "calm_range",
        "volatile_range",
    ]

    result.loc[mask, "regime"] = pd.Series(
        pd.NA, index=result.index, dtype="string"
    )
    for condition, label in zip(conditions, labels):
        result.loc[condition, "regime"] = label
        result.loc[condition, "regime_name"] = REGIME_NAMES[label]

    return result
