# Baseline run on Agents of Chaos

I used Denise Case's [example pipeline](https://github.com/denisecase/nlp-06-nlp-pipeline)
as the baseline for Module 6. It retrieves the
[Agents of Chaos abstract](https://arxiv.org/abs/2602.20021), verifies that the
expected HTML elements are present, and uses spaCy to normalize the text and
filter punctuation and stopwords. The Analyze stage counts tokens before the
Load stage writes the processed row to a CSV.

## Reproduce the run

From the repository root, run the command in the README.

```bash
uv sync --locked
uv run --locked python -m nlp.pipeline_web_html
```

## Observed results

The pipeline logged successful HTML validation and completed all five stages.
It saved the raw HTML, a processed CSV row, a top-20 frequency chart, and a
word cloud.

| Metric | Baseline |
| --- | ---: |
| Raw abstract word count | 177 |
| Cleaned tokens | 130 |
| Distinct cleaned tokens | 118 |
| Type–token ratio | 0.9077 |

The most frequent tokens were **report**, **agents**, and **system**, each
with three occurrences. The high type–token ratio reflects the limited
repetition in this short, cleaned abstract.

[Baseline frequency chart](images/case_top_tokens.png) ·
[Baseline word cloud](images/case_wordcloud.png)
