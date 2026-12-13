import numpy as np
import pandas as pd
import pytest

from market_regime_lab.features import calculate_features
from market_regime_lab.regimes import classify_regimes


def test_log_returns_match_definition():
    prices = pd.Series([100.0, 110.0, 121.0])
    result = calculate_features(prices, window=2)
    assert result["log_return"].iloc[1] == pytest.approx(np.log(1.1))


def test_invalid_prices_are_rejected():
    with pytest.raises(ValueError, match="positive"):
        calculate_features(pd.Series([100.0, 0.0, 101.0]), window=2)


def test_window_must_be_at_least_two():
    with pytest.raises(ValueError, match="at least 2"):
        calculate_features(pd.Series([100.0, 101.0]), window=1)


def test_regime_labels_only_after_warmup():
    index = pd.bdate_range("2024-01-01", periods=40)
    prices = pd.Series(np.exp(np.linspace(0, 0.2, 40)), index=index)
    features = calculate_features(prices, window=10)
    result = classify_regimes(features)
    assert result["regime"].iloc[:10].isna().all()
    assert result["regime"].iloc[10:].notna().any()


def test_missing_columns_raise_error():
    with pytest.raises(ValueError, match="missing required columns"):
        classify_regimes(pd.DataFrame({"close": [100, 101]}))
