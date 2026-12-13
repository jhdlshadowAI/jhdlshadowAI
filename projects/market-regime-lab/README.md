# Market Regime Research Lab

A small, reproducible quantitative research project for studying how price trend and realized volatility interact across market environments.

> Research and education only. The regime labels are transparent heuristics, not forecasts or trading signals.

## Run it in Google Colab

**No local Python installation is needed.** [Open the runnable notebook in Google Colab](https://colab.research.google.com/github/jhdlshadowAI/jhdlshadowAI/blob/main/projects/market-regime-lab/notebooks/Market_Regime_Research_Lab.ipynb), then run the cells from top to bottom. It installs dependencies, runs the synthetic-data demo, displays the chart and output preview, and runs the tests. An optional final section lets you upload your own CSV.

## What it does

- Loads daily closing prices from a CSV, or generates a deterministic synthetic series for a quick demo.
- Computes log returns, rolling annualized volatility, and a rolling trend score.
- Classifies observations into four interpretable states: **calm trend**, **volatile trend**, **calm range**, and **volatile range**.
- Exports a feature table and a regime timeline chart.
- Includes unit tests for the core calculations.

## Project structure

```text
market-regime-lab/
├── notebooks/
│   └── Market_Regime_Research_Lab.ipynb
├── src/market_regime_lab/
│   ├── __init__.py
│   ├── features.py
│   ├── regimes.py
│   └── run.py
├── tests/
│   └── test_features.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Run locally

Python 3.10 or newer is recommended. From the repository root:

```bash
cd projects/market-regime-lab
python -m venv .venv
# Windows: .venv\\Scripts\\activate
source .venv/bin/activate

pip install -r requirements.txt
pip install -e .
python -m market_regime_lab.run --demo
```

The demo writes:
- `outputs/regime_analysis.csv`
- `outputs/regime_timeline.png`

## Use your own data

Provide a CSV containing a `date` column and a `close` column:

```bash
python -m market_regime_lab.run --input data/prices.csv
```

Dates should be parseable and closing prices must be positive. The tool sorts observations by date and removes duplicate dates.

## Method

For price (P_t), the continuously compounded return is:

```text
r_t = ln(P_t / P_(t-1))
```

The rolling annualized volatility is:

```text
sigma_t = std(r, window) * sqrt(252)
```

The trend score is the absolute rolling mean return divided by rolling return standard deviation, scaled by the square root of the window. It is a descriptive signal-to-noise measure, not a predictive statistic.

Thresholds are estimated from the sample distribution (median volatility and median trend score) so the demo can run without hard-coded asset-specific levels. This means labels are relative to the selected sample and can change when the sample changes.

| Trend strength | Volatility | Label |
|---|---|---|
| High | Low | Calm trend |
| High | High | Volatile trend |
| Low | Low | Calm range |
| Low | High | Volatile range |

## Research cautions

- Rolling windows create an initial warm-up period with missing values.
- Full-sample median thresholds are descriptive and introduce look-ahead if used in a live strategy. For point-in-time research, replace them with expanding or rolling thresholds.
- Regime classification is sensitive to window length, asset, sampling frequency, and market structure.
- Synthetic demo data is for software validation, not evidence of market behavior.
- No transaction costs, slippage, execution assumptions, or out-of-sample strategy results are included.

## Next research extensions

1. Compare rule-based labels with Gaussian mixture or hidden Markov models.
2. Evaluate regime persistence and transition probabilities.
3. Test stability across assets and sampling frequencies.
4. Add walk-forward threshold estimation to eliminate full-sample look-ahead.
5. Study whether regime-conditioned risk estimates improve portfolio risk management.

## Tests and continuous integration

Run the test suite locally:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
```

A GitHub Actions workflow runs the tests on relevant pushes and pull requests. The workflow is configured, but its first hosted run has not yet been verified.

## Research documentation

- [Research notes and experiment log](RESEARCH_NOTES.md)
- [Contribution guidelines](CONTRIBUTING.md)

## License

MIT.
