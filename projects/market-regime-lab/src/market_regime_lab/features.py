"""Feature engineering for daily price series."""
from __future__ import annotations

import numpy as np
import pandas as pd


def calculate_features(
    prices: pd.Series,
    window: int = 20,
    periods_per_year: int = 252,
) -> pd.DataFrame:
    """Calculate log returns, annualized volatility and trend strength.

    Parameters
    ----------
    prices:
        Positive price observations indexed by date.
    window:
        Number of observations in each rolling window.
    periods_per_year:
        Annualization factor (252 is a common convention for daily equity data).

    Returns
    -------
    pandas.DataFrame
        Columns: close, log_return, realized_volatility, trend_score.
    """
    if window < 2:
        raise ValueError("window must be at least 2")
    if periods_per_year <= 0:
        raise ValueError("periods_per_year must be positive")

    clean = pd.to_numeric(prices, errors="coerce").dropna().astype(float)
    if clean.empty:
        raise ValueError("prices must contain at least one valid observation")
    if (clean <= 0).any():
        raise ValueError("all prices must be positive")

    returns = np.log(clean / clean.shift(1))
    rolling = returns.rolling(window=window, min_periods=window)

    volatility = rolling.std(ddof=1) * np.sqrt(periods_per_year)
    rolling_mean = rolling.mean()
    rolling_std = rolling.std(ddof=1).replace(0.0, np.nan)
    trend_score = (rolling_mean.abs() / rolling_std) * np.sqrt(window)

    return pd.DataFrame(
        {
            "close": clean,
            "log_return": returns,
            "realized_volatility": volatility,
            "trend_score": trend_score,
        },
        index=clean.index,
    )
