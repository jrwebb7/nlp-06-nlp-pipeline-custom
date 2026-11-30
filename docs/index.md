# How stopword removal changes an arXiv abstract

Web Mining and Applied NLP · Module 6 · James Webb (`jrwebb7`) · November 2026

## Question

Which terms rise or fall in the frequency ranking when spaCy stopwords are
removed from the abstract of *Attention Is All You Need*?

I worked with this same abstract in [Module 5](https://github.com/jrwebb7/nlp-05-web-documents-custom).
That project extracted the text and calculated sentence-level measures. In
Module 6, I plan to use the abstract to compare vocabulary under two cleaning
settings.

## Comparison plan

Run the Extract, Validate, Transform, Analyze, Load (EVTAL) pipeline twice on
the [same arXiv abstract](https://arxiv.org/abs/1706.03762). Use the same HTML
extraction, tokenizer, lowercasing, and punctuation rules in both runs. Retain
spaCy stopwords in one run and remove them in the other. Compare the top 15
token counts, total tokens, unique tokens, and the type–token ratio. Use ranked
bar charts for counts and a word cloud to scan prominent terms.

The baseline pipeline comes from [Denise Case's example](https://github.com/denisecase/nlp-06-nlp-pipeline)
and uses a different abstract, *Agents of Chaos*. The custom comparison will
use the selected paper in the next workflow.

## Project links

- [Custom repository](https://github.com/jrwebb7/nlp-06-nlp-pipeline-custom)
- [Baseline pipeline in the custom repo](https://github.com/jrwebb7/nlp-06-nlp-pipeline-custom/blob/main/src/nlp/pipeline_web_html.py)
- [Project instructions](project-instructions.md)
- [Glossary](glossary.md)
- [NLP evolution](nlp-evolution.md)
- [Professional Python Workflow Guide](https://denisecase.github.io/pro-analytics-02/)
