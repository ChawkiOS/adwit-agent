"""Classify an ad creative into a taxonomy category.

Not implemented yet: it will send the creative to a vision model with a prompt built
from taxonomy.yaml, and return a category, a confidence and a short justification.
Low-confidence results go to human review instead of being guessed.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Classification:
    category: str
    confidence: float  # 0-1
    reason: str
    secondary: tuple[str, ...] = ()
    needs_review: bool = False


def classify(image: Path, landing_url: str | None = None, ad_network: str | None = None) -> Classification:
    raise NotImplementedError("The classifier will be implemented after the ad collection test.")
