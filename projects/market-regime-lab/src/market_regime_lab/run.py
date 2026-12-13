"""Command-line entry point for the Market Regime Research Lab."""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from market_regime_lab.features import calculate_features
from market_regime_lab.regimes import classify_regimes


def make_demo_prices(observations: int = 750, seed: int = 17) -> pd.Series:
    """Create deterministic synthetic prices with changing drift/volatility."""
    rng = np.random.default_rng(seed)
    regimes = [
        (250, 0.00045, 0.006),
        (180, -0.00015, 0.018),
        (160, 0.00055, 0.010),
        (160, 0.00005, 0.022),
    ]
    returns = np.concatenate(
        [rng.normal(drift, vol, size=count) for count, drift, vol in regimes]
    )[:observations]
    index = pd.bdate_range("2020-01-01", periods=len(returns))
    prices = 100.0 * np.exp(np.cumsum(returns))
    return pd.Series(prices, index=index, name="close")


def load_prices(path: Path) -> pd.Series:
    """Load a CSV with date and close columns."""
    frame = pd.read_csv(path)
    required = {"date", "close"}
    missing = required.difference(frame.columns.str.lower())
    if missing:
        raise ValueError(f"CSV must contain columns: date, close")

    frame.columns = frame.columns.str.lower()
    frame["date"] = pd.to_datetime(frame["date"], errors="coerce")
    frame["close"] = pd.to_numeric(frame["close"], errors="coerce")
    frame = frame.dropna(subset=["date", "close"])
    frame = frame.sort_values("date").drop_duplicates("date", keep="last")
    if frame.empty:
        raise ValueError("CSV contains no valid date/close observations")
    return frame.set_index("date")["close"]


def save_chart(result: pd.DataFrame, destination: Path) -> None:
    """Save a price chart with regime observations shown as a scatter overlay."""
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(result.index, result["close"], color="#9CA3AF", lw=1.2, label="Close")

    palette = {
        "calm_trend": "#2A9D8F",
        "volatile_trend": "#E76F51",
        "calm_range": "#457B9D",
        "volatile_range": "#E9C46A",
    }
    for regime, color in palette.items():
        subset = result[result["regime"] == regime]
        if not subset.empty:
            ax.scatter(
                subset.index, subset["close"], s=9, alpha=0.75,
                color=color, label=regime.replace("_", " ").title(),
            )

    ax.set_title("Market Regime Research Lab")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.grid(alpha=0.2)
    ax.legend(frameon=False, ncol=2)
    fig.tight_layout()
    fig.savefig(destination, dpi=160)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="CSV containing date and close")
    parser.add_argument("--demo", action="store_true", help="use synthetic demo data")
    parser.add_argument("--window", type=int, default=20)
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    args = parser.parse_args()

    if bool(args.input) == bool(args.demo):
        parser.error("choose exactly one of --input PATH or --demo")

    prices = load_prices(args.input) if args.input else make_demo_prices()
    features = calculate_features(prices, window=args.window)
    result = classify_regimes(features)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.output_dir / "regime_analysis.csv"
    chart_path = args.output_dir / "regime_timeline.png"
    result.to_csv(csv_path, index_label="date")
    save_chart(result.dropna(subset=["regime"]), chart_path)

    print(f"Saved analysis: {csv_path}")
    print(f"Saved chart:    {chart_path}")
    print("\nRegime observation counts:")
    print(result["regime_name"].value_counts(dropna=True).to_string())


if __name__ == "__main__":
    main()
