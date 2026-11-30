# How stopword removal changes an arXiv abstract

[![CI](https://github.com/jrwebb7/nlp-06-nlp-pipeline-custom/actions/workflows/ci-python-zensical.yml/badge.svg)](https://github.com/jrwebb7/nlp-06-nlp-pipeline-custom/actions/workflows/ci-python-zensical.yml)

**Project author** James Webb (`jrwebb7`), 2026-11

Module 6 of Web Mining and Applied NLP. The project builds on the Module 5
analysis of *Attention Is All You Need*. This time I plan to use the abstract
to see how retaining or removing common words affects what shows up in a
frequency chart.

## Planned experiment

Process the same arXiv abstract twice, keeping the HTML extraction, tokenizer,
lowercasing, and punctuation handling consistent. Remove spaCy stopwords in one
run and retain them in the other. Compare the top 15 tokens, total and unique
token counts, and type–token ratio, which is the number of distinct tokens
divided by the total token count. The ranked bar charts will show which words
move into or out of the top 15. A word cloud will give a quick view of prominent
terms.

The setup starts with Denise Case's baseline pipeline and its example abstract,
*Agents of Chaos*. The comparison on the selected paper is the next project
step.

## Run the baseline

Install Git and [uv](https://docs.astral.sh/uv/getting-started/installation/).
From a terminal, clone this repo and sync its Python 3.14 environment.

```bash
git clone https://github.com/jrwebb7/nlp-06-nlp-pipeline-custom.git
cd nlp-06-nlp-pipeline-custom
uv sync --locked
uv run --locked python -m nlp.pipeline_web_html
```

The EVTAL pipeline extracts the HTML, validates the expected page elements,
transforms the abstract into structured data, analyzes token frequencies, and
loads the processed row into a CSV.

| Baseline output | Location |
| --- | --- |
| Raw HTML | `data/raw/case_raw.html` |
| Metadata and NLP metrics | `data/processed/case_processed.csv` |
| Frequency chart | `data/processed/case_top_tokens.png` |
| Word cloud | `data/processed/case_wordcloud.png` |

## Verify the setup

```bash
uvx prek run --all-files
uv run --locked python -m pytest
uv run --locked python -m zensical build
```

## Links

- [Project documentation](https://jrwebb7.github.io/nlp-06-nlp-pipeline-custom/)
- [Module 5 project](https://github.com/jrwebb7/nlp-05-web-documents-custom)
- [Selected abstract on arXiv](https://arxiv.org/abs/1706.03762)
- [Denise Case's template](https://github.com/denisecase/nlp-06-nlp-pipeline)
- [Professional Python Workflow Guide](https://denisecase.github.io/pro-analytics-02/)

I used AI assistance to prepare the project setup and draft the documentation.
[AI use notice](AI_USE.md)
