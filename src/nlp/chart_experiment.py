"""Repeat the example with a 15-token bar chart.

James Webb (jrwebb7), 2026-11.
"""

import logging
from pathlib import Path

from nlp.config import HTTP_REQUEST_HEADERS, PAGE_URL
from nlp.stage01_extract import run_extract
from nlp.stage02_validate import run_validate
from nlp.stage03_transform import run_transform
from nlp.stage04_analyze import run_analyze
from nlp.stage05_load import run_load


def main() -> None:
    """Run the example stages with only the chart limit changed."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    log = logging.getLogger(__name__)
    output_dir = Path("data/generated/chart-experiment")
    output_dir.mkdir(parents=True, exist_ok=True)

    html = run_extract(
        PAGE_URL, HTTP_REQUEST_HEADERS, output_dir / "case_raw.html", log
    )
    soup = run_validate(html, log)
    frame = run_transform(soup, log)
    run_analyze(frame, log, output_dir=output_dir, top_n=15)
    run_load(frame, output_dir / "case_processed.csv", log)


if __name__ == "__main__":
    main()
