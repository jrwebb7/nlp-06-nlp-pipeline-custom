"""Compare token counts across the two stopword settings.

James Webb (jrwebb7), 2026-11.
"""

from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import pandas as pd
from wordcloud import WordCloud

TOP_N = 15


def run_analyze_comparison(
    tokens_by_setting: dict[str, list[str]], output_dir: Path
) -> pd.DataFrame:
    """Return exact counts per token and write the chart and word cloud."""
    counts = {setting: Counter(tokens) for setting, tokens in tokens_by_setting.items()}
    _plot_token_comparison(counts, output_dir / "attention-token-frequencies.png")

    # Pass exact filtered counts so WordCloud does not apply a second set of rules.
    cloud = WordCloud(
        width=960,
        height=500,
        background_color="white",
        colormap="viridis",
        random_state=42,
    ).generate_from_frequencies(counts["removed"])
    cloud.to_image().quantize(colors=128).save(
        output_dir / "attention-word-cloud.png", optimize=True
    )

    return pd.DataFrame(
        {
            "token": token,
            "stopwords_kept": counts["kept"][token],
            "stopwords_removed": counts["removed"][token],
        }
        for token in sorted(
            counts["kept"],
            key=lambda word: (-counts["kept"][word], word),
        )
    )


def _plot_token_comparison(counts: dict[str, Counter[str]], output_path: Path) -> None:
    """Plot top tokens using the same count scale for both conditions."""
    fig, axes = plt.subplots(ncols=2, figsize=(10, 6.2), sharex=True)
    colors = ("#2b557d", "#246b58")

    for ax, (setting, counter), color in zip(axes, counts.items(), colors, strict=True):
        ranked = sorted(counter.items(), key=lambda item: (-item[1], item[0]))[:TOP_N]
        terms, frequencies = zip(*ranked, strict=True)
        bars = ax.barh(terms, frequencies, color=color)
        ax.bar_label(bars, padding=4, fontsize=9)
        ax.invert_yaxis()
        ax.set_title(f"Stopwords {setting}", loc="left", fontweight="bold")
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.grid(axis="x", alpha=0.2)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        ax.spines[["top", "right", "left"]].set_visible(False)

    max_count = max(counts["kept"].values())
    axes[0].set_xlim(0, max_count + 1.5)
    fig.suptitle(f"Top {TOP_N} tokens in Attention Is All You Need", fontweight="bold")
    fig.supxlabel("Occurrences in the abstract")
    fig.tight_layout()
    fig.savefig(output_path, dpi=140)
    plt.close(fig)
