"""Configuration loader for domain schemas and pipeline thresholds."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field

DEFAULT_CONFIG_PATH = Path(__file__).resolve().parents[2] / "configs" / "domains.yaml"


class DomainConfig(BaseModel):
    base_fields: list[str]
    offer_fields: list[str]
    lookup_threshold: float = Field(default=0.75, ge=0.0, le=1.0)
    canonical_values: dict[str, list[str]] = Field(default_factory=dict)


class RouterConfig(BaseModel):
    min_confidence: float = Field(default=0.45, ge=0.0, le=1.0)
    fallback_domain: str = "other"


class PipelineConfig(BaseModel):
    domains: dict[str, DomainConfig]
    router: RouterConfig = Field(default_factory=RouterConfig)


def load_config(path: Path | str = DEFAULT_CONFIG_PATH) -> PipelineConfig:
    """Load and validate pipeline configuration from YAML."""
    raw: dict[str, Any] = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return PipelineConfig.model_validate(raw)
