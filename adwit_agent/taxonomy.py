"""Load and validate the Adwit ad taxonomy."""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache
from importlib import resources

import yaml


@dataclass(frozen=True)
class Category:
    id: str
    label: str
    severity: str
    definition: str
    examples: tuple[str, ...] = field(default_factory=tuple)
    not_this: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class Taxonomy:
    version: str
    severity_levels: dict[str, int]
    categories: tuple[Category, ...]

    def get(self, category_id: str) -> Category:
        for c in self.categories:
            if c.id == category_id:
                return c
        raise KeyError(f"Unknown category: {category_id}")

    def severity_score(self, category_id: str) -> int:
        return self.severity_levels[self.get(category_id).severity]

    @property
    def ids(self) -> tuple[str, ...]:
        return tuple(c.id for c in self.categories)


@lru_cache(maxsize=1)
def load_taxonomy() -> Taxonomy:
    """Load the bundled taxonomy.yaml and check it is consistent."""
    text = resources.files("adwit_agent").joinpath("taxonomy.yaml").read_text(encoding="utf-8")
    raw = yaml.safe_load(text)

    levels = {str(k): int(v) for k, v in raw["severity_levels"].items()}
    categories = tuple(
        Category(
            id=c["id"],
            label=c["label"],
            severity=c["severity"],
            definition=" ".join(c["definition"].split()),
            examples=tuple(c.get("examples", [])),
            not_this=tuple(c.get("not_this", [])),
        )
        for c in raw["categories"]
    )

    ids = [c.id for c in categories]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate category id in taxonomy")
    for c in categories:
        if c.severity not in levels:
            raise ValueError(f"Category {c.id} has unknown severity {c.severity!r}")
    if "ok" not in ids:
        raise ValueError("Taxonomy must contain an 'ok' category")

    return Taxonomy(version=str(raw["version"]), severity_levels=levels, categories=categories)
