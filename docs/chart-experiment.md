# Chart experiment on Agents of Chaos

The 20-bar chart makes it harder to scan an abstract in which many tokens
appear once. I predicted that showing the top 15 tokens would make the chart
easier to scan. The first 15 terms and their counts should stay the same,
because the chart limit is applied after tokenization and feature calculation.

The experiment passes `top_n=15` to the example Analyze stage and uses the
same [Agents of Chaos abstract](https://arxiv.org/abs/2602.20021). The
[baseline run](baseline.md) used the example's default of 20.

## Run the experiment

```bash
uv run --locked python -m nlp.chart_experiment
```

The raw HTML, processed CSV, and charts from this run are saved under
`data/generated/chart-experiment/`.

## Observed effect

The bar chart showed 15 terms. The first 15 ranked terms and their counts
matched the baseline. The processed CSVs were identical, including 130 cleaned
tokens, 118 distinct tokens, and a type–token ratio of 0.9077. The chart limit
controls how much of the frequency distribution the reader sees. Five terms
with one occurrence each fell outside the displayed range.

![A 15-bar frequency chart for Agents of Chaos. Report, agents, and system are tied at three occurrences.](images/agents-of-chaos-top-15.png)
