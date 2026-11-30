"""Build two token sets from the same arXiv abstract.

James Webb (jrwebb7), 2026-11.
"""

import logging

from bs4 import BeautifulSoup
import pandas as pd

from nlp.stage03_transform import nlp, run_transform


def run_transform_comparison(
    soup: BeautifulSoup, log: logging.Logger
) -> tuple[pd.DataFrame, dict[str, list[str]]]:
    """Keep extraction and tokenization fixed while varying stopword removal."""
    source = run_transform(soup, log).iloc[0]
    abstract = str(source["abstract_raw"])
    words = [
        token
        for token in nlp.make_doc(abstract.lower())
        if not (token.is_space or token.is_punct)
    ]
    tokens_by_setting = {
        "kept": [token.text for token in words],
        "removed": [token.text for token in words if not token.is_stop],
    }

    rows = []
    for setting, tokens in tokens_by_setting.items():
        token_count = len(tokens)
        unique_token_count = len(set(tokens))
        rows.append(
            {
                "arxiv_id": source["arxiv_id"],
                "title": source["title"],
                "author_count": source["author_count"],
                "abstract_word_count": source["abstract_word_count"],
                "stopwords": setting,
                "token_count": token_count,
                "unique_token_count": unique_token_count,
                "type_token_ratio": round(unique_token_count / token_count, 4)
                if token_count
                else 0.0,
            }
        )

    return pd.DataFrame(rows), tokens_by_setting
