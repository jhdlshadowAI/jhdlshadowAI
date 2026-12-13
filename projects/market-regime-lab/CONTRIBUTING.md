# Contributing

Thanks for taking an interest in the Market Regime Research Lab.

This is an educational research codebase. Contributions should improve correctness, clarity, reproducibility, or the quality of the research methodology.

## Before opening a pull request

1. Open an issue describing the problem or proposed change.
2. Keep changes focused and explain the reasoning.
3. Add or update tests for changed calculations and edge cases.
4. Run the test suite locally:

   ```bash
   python -m pip install -e ".[dev]"
   python -m pytest -q
   ```

5. Update the README when behavior, assumptions, inputs, or outputs change.

## Research standards

- State assumptions and parameter choices explicitly.
- Avoid look-ahead bias and data leakage.
- Separate synthetic demonstrations from empirical findings.
- Do not describe descriptive labels as predictive signals.
- Include relevant limitations and reproducible steps.
- Never invent performance results, datasets, benchmarks, or citations.

## Pull request checklist

- [ ] The change has a clear purpose.
- [ ] Tests cover the changed behavior.
- [ ] Existing tests pass.
- [ ] Documentation reflects the change.
- [ ] Research claims are supported and limitations are stated.
