"""Turn the ads observed in an app into a risk score.

Draft formula (v0.1), meant to be simple and explainable:
    risk = 100 * (sum of severity of each observed ad) / (max severity * number of ads)
So an app whose ads are all high-severity scores 100, an app with only OK ads scores 0.
Apps with too few observed ads get no score, to avoid judging on a handful of samples.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

from .taxonomy import Taxonomy, load_taxonomy

MIN_ADS_FOR_SCORE = 20


@dataclass(frozen=True)
class AppScore:
    app_id: str
    ads_observed: int
    risk: int | None  # 0-100, None when not enough ads were observed
    by_category: dict[str, int]

    @property
    def label(self) -> str:
        if self.risk is None:
            return "not enough data"
        if self.risk >= 40:
            return "high risk"
        if self.risk >= 15:
            return "some risk"
        return "low risk"


def score_app(app_id: str, ad_categories: list[str], taxonomy: Taxonomy | None = None,
              min_ads: int = MIN_ADS_FOR_SCORE) -> AppScore:
    """Score an app from the primary categories of the ads observed in it."""
    tax = taxonomy or load_taxonomy()
    counts = Counter(ad_categories)
    for cid in counts:
        tax.get(cid)  # raises on unknown category

    n = len(ad_categories)
    if n < min_ads:
        return AppScore(app_id, n, None, dict(counts))

    max_sev = max(tax.severity_levels.values())
    total = sum(tax.severity_score(cid) * k for cid, k in counts.items())
    risk = round(100 * total / (max_sev * n))
    return AppScore(app_id, n, risk, dict(counts))
