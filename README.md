# How stopword removal changes an arXiv abstract

[![CI](https://github.com/jrwebb7/nlp-06-nlp-pipeline-custom/actions/workflows/ci-python-zensical.yml/badge.svg)](https://github.com/jrwebb7/nlp-06-nlp-pipeline-custom/actions/workflows/ci-python-zensical.yml)

**Project author** James Webb (`jrwebb7`) · November 2026

This Web Mining and Applied NLP project compares two token rankings from
the abstract of *Attention Is All You Need*. Removing spaCy stopwords reduced
the token count from 175 to 104 and brought **attention** into the top 15
without changing its count of two. The
[published project report](https://jrwebb7.github.io/nlp-06-nlp-pipeline-custom/)
shows the charts, exact counts, and the tradeoff in what the cleaning step
retains.

## Run the project

Install [Git](https://git-scm.com/downloads) and
[uv](https://docs.astral.sh/uv/getting-started/installation/). From a terminal,
clone the repository and run the stopword comparison. If you already cloned
it, open the repository root and start with `uv python install`. The
comparison downloads the version 7 arXiv page and needs an internet connection.

```bash
git clone https://github.com/jrwebb7/nlp-06-nlp-pipeline-custom.git
cd nlp-06-nlp-pipeline-custom
uv python install
uv sync --locked
uv run --locked python -m nlp.pipeline_web_html_custom
```

Look for `Comparison complete` in the terminal. In `data/generated/attention/`,
open `stopword-metrics.csv` to check the token counts of 175 and 104. The
`attention-token-frequencies.png` chart shows both top-15 rankings, and
`token-frequencies.csv` lets you check that **attention** appears twice under
both cleaning settings. The folder also contains the source HTML and the
filtered word cloud.

The [original pipeline](docs/baseline.md) and
[chart experiment](docs/chart-experiment.md) use a different abstract. Run
either from the repository root if you want to reproduce those results.

| Workflow | Command | Output |
| --- | --- | --- |
| Original pipeline | `uv run --locked python -m nlp.pipeline_web_html` | HTML, CSV, top-20 chart, and word cloud in `data/raw/` and `data/processed/` |
| Chart experiment | `uv run --locked python -m nlp.chart_experiment` | Top-15 chart and pipeline outputs in `data/generated/chart-experiment/` |

## Results

- [Stopword metrics CSV](docs/data/stopword-metrics.csv)
- [Exact token frequencies CSV](docs/data/token-frequencies.csv)
- [Top 15 token comparison](docs/images/attention-token-frequencies.png)
- [Word cloud after stopword removal](docs/images/attention-word-cloud.png)
- [Methods and interpretation](docs/index.md)

## Verify the project

```bash
uvx prek run --all-files
uv run --locked ty check
uv run --locked python -m pytest
uv run --locked python -m zensical build
```

The tests use fixed HTML to exercise both pipelines without contacting arXiv.

## Sources and attribution

- [Attention Is All You Need, arXiv v7](https://arxiv.org/abs/1706.03762v7)
- [Module 5 project](https://github.com/jrwebb7/nlp-05-web-documents-custom)
- [Denise Case's Module 6 example](https://github.com/denisecase/nlp-06-nlp-pipeline)
- [Professional Python Workflow Guide](https://denisecase.github.io/pro-analytics-02/)
- [License](LICENSE)

AI assistance was used for the implementation, verification, and documentation.
[AI use notice](AI_USE.md)
