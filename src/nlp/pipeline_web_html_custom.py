"""Run the EVTAL stopword comparison on Attention Is All You Need.

James Webb (jrwebb7), 2026-11.
"""

import logging
from pathlib import Path

from nlp.config import HTTP_REQUEST_HEADERS
from nlp.stage01_extract import run_extract
from nlp.stage02_validate import run_validate
from nlp.stage03_transform_custom import run_transform_comparison
from nlp.stage04_analyze_custom import run_analyze_comparison
from nlp.stage05_load import run_load

SOURCE_URL = "https://arxiv.org/abs/1706.03762v7"
OUTPUT_DIR = Path("data/generated/attention")


def main() -> None:
    """Fetch the abstract once and save the two-condition comparison."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    log = logging.getLogger(__name__)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    html = run_extract(SOURCE_URL, HTTP_REQUEST_HEADERS, OUTPUT_DIR / "raw.html", log)
    soup = run_validate(html, log)
    summary, tokens_by_setting = run_transform_comparison(soup, log)
    frequencies = run_analyze_comparison(tokens_by_setting, OUTPUT_DIR)
    run_load(summary, OUTPUT_DIR / "stopword-metrics.csv", log)
    run_load(frequencies, OUTPUT_DIR / "token-frequencies.csv", log)

    log.info("\n%s", summary.to_string(index=False))
    log.info("Comparison complete. Results saved to %s", OUTPUT_DIR)


if __name__ == "__main__":
    main()
