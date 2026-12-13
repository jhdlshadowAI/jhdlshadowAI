# Research Notes

This file is the working record for experiments in the Market Regime Research Lab.

## Current baseline

- **Question:** Can simple rolling measures of trend strength and realized volatility provide an interpretable description of market conditions?
- **Features:** Log returns, rolling annualized volatility, and a rolling trend score.
- **Labels:** Four heuristic states formed from sample-median thresholds.
- **Data:** Deterministic synthetic data for the software demonstration; user-supplied daily close CSV for exploratory analysis.
- **Status:** Initial implementation. No empirical result or trading-performance claim is established.

## Known methodological limitations

1. Full-sample median thresholds use information from the entire sample. They are unsuitable for point-in-time or live classification.
2. Labels depend on the selected asset, date range, sampling frequency, and rolling window.
3. The current feature set uses closing prices only and omits volume, liquidity, and market microstructure.
4. No benchmark, out-of-sample evaluation, transaction costs, or execution model is included.

## Experiment log

Copy this section for each experiment. Keep unsuccessful results and parameter changes in the record.

### Experiment: [short name]

- **Date:**
- **Research question:**
- **Hypothesis:**
- **Dataset and date range:**
- **Data source and retrieval date:**
- **Asset(s) and frequency:**
- **Parameters:**
- **Method:**
- **Validation design:**
- **Observed result:**
- **Robustness checks:**
- **Limitations:**
- **Conclusion:**
- **Reproduction command / notebook:**

## Planned investigations

- Replace full-sample thresholds with expanding or rolling point-in-time estimates.
- Measure regime persistence and transition probabilities.
- Compare heuristic labels with probabilistic state models.
- Test sensitivity across assets, windows, and sampling frequencies.
- Evaluate whether regime-conditioned volatility estimates add value against simple baselines.
