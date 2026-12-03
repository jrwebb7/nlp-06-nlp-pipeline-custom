# How stopword removal changes an arXiv abstract

James Webb (`jrwebb7`) · Web Mining and Applied NLP · November 2026

I wanted to see which terms move into or out of the top 15 when spaCy stopwords
are removed from the abstract of *Attention Is All You Need*. The same abstract
that I used for sentence-level analysis in
[Module 5](https://github.com/jrwebb7/nlp-05-web-documents-custom) let me test one
cleaning decision while keeping the source text fixed.

[Reproduce the comparison and check your outputs](#reproduce-and-inspect).

## Data and method

The pipeline retrieved the HTML for
[*Attention Is All You Need*, arXiv version 7](https://arxiv.org/abs/1706.03762v7)
and saved a local copy. BeautifulSoup verified the title, authors, abstract,
subject header, and submission information. The analysis used the abstract
text alone. The source page listed eight authors, and the abstract contained
166 whitespace-delimited words.

The Extract, Validate, Transform, Analyze, Load (EVTAL) workflow processed
one HTML snapshot. Both conditions lowercased the text and used spaCy's
English tokenizer to exclude punctuation and whitespace. The second condition
also removed tokens marked as stopwords by spaCy. The tokenizer can split
a hyphenated expression such as `encoder-decoder` into multiple tokens, so
the token count can exceed the raw whitespace count.

Python's `Counter` tallied exact token frequencies. The top 15 terms in each
chart are ranked by count, with alphabetical ordering for ties. Pandas wrote
the summary metrics and exact counts to CSV. Matplotlib drew the bar charts
on the same count scale. WordCloud used the filtered counts from the pipeline
directly.

## Results

| Metric | Stopwords kept | Stopwords removed |
| --- | ---: | ---: |
| Total tokens | 175 | 104 |
| Distinct tokens | 113 | 79 |
| Type–token ratio | 0.6457 | 0.7596 |

![Two ranked bar charts show that the most frequent term changes from the at 12 occurrences to models at four. Attention appears twice and is shown in the filtered top 15.](images/attention-token-frequencies.png)

With stopwords kept, **the** appeared 12 times and **on** and **to** appeared six
times each. After filtering, **models** led with four occurrences. **Training**,
**translation**, and **bleu** each appeared three times. **Attention**, **encoder**,
and **decoder** each appeared twice in both token sets and entered the top 15
after filtering. The frequency chart makes it easier to see vocabulary about
model architecture and translation.

![Word cloud for the filtered abstract, with models, training, translation, and bleu among the prominent terms.](images/attention-word-cloud.png)

## Interpretation and limitations

Filtering removed 71 tokens and 34 distinct terms. The type–token ratio rose
because the total token count fell faster than the distinct count. The result
shows that repeated stopwords contributed to the lower ratio in the first
condition.

Filtering also removed **less**, which the abstract used when describing
training time. That illustrates why I would keep the original sentences for
closer reading. This comparison covers one short abstract, and token counts
cannot determine a term's meaning in context. Terms tied at the 15th position
also depend on the ordering rule. A follow-up could compare document frequency
across several abstracts and read the sentences around their recurring terms.

## Reproduce and inspect

From the repository root, create the Python 3.14 environment using the
committed lockfile and run the custom comparison. The command needs access to
arXiv to fetch the source page.

```bash
uv python install
uv sync --locked
uv run --locked python -m nlp.pipeline_web_html_custom
```

Once the terminal reports `Comparison complete`, open
`data/generated/attention/stopword-metrics.csv` and confirm that the two rows
show 175 and 104 total tokens. Then compare the bar chart with the exact
frequency CSV in the same folder. **Attention** counts twice in both settings,
and removing stopwords places it in the filtered top 15.

- [Download the stopword metrics CSV](data/stopword-metrics.csv)
- [Download the exact token counts CSV](data/token-frequencies.csv)
- [Original pipeline and baseline results](baseline.md)
- [20-to-15-term chart experiment](chart-experiment.md)
- [GitHub repository and setup instructions](https://github.com/jrwebb7/nlp-06-nlp-pipeline-custom)
- [Denise Case's Module 6 example](https://github.com/denisecase/nlp-06-nlp-pipeline)
- [Professional Python Workflow Guide](https://denisecase.github.io/pro-analytics-02/)
