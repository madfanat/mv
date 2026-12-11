"""Data contracts for the 4-stage Categorization ML pipeline.

Mirrors the architecture in docs/categorization.md:
    Input -> Domain Router -> Offer Extractor -> Base Lookup -> [Base Extractor] -> Output

Keeping explicit Pydantic schemas between stages gives us:
1. Strict boundaries so each ML model can be swapped independently (e.g., TF-IDF -> ruBERT).
2. Self-documenting JSON contracts ready for FastAPI and Go microservice integration.
3. Easy per-stage evaluation (oracle inputs vs end-to-end cascading evaluation).
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Domain = Literal["food", "clothes", "footwear", "electronics", "other"]
BaseStatus = Literal["verified", "pending"]


class CategorizationRequest(BaseModel):
    """Raw product description entering the Categorization pipeline."""

    text: str = Field(..., min_length=1, description="Raw product title or receipt line")
    hint_domain: Domain | None = Field(
        default=None,
        description="Optional domain override (e.g., from store MCC code)",
    )


class DomainPrediction(BaseModel):
    """Output of Stage 1: Domain Router."""

    domain: Domain
    confidence: float = Field(..., ge=0.0, le=1.0)
    probabilities: dict[str, float] = Field(default_factory=dict)


class ExtractedSpan(BaseModel):
    """Character-level span of an extracted offer attribute in the input text."""

    label: str
    text: str
    start: int = Field(..., ge=0)
    end: int = Field(..., ge=0)
    source: Literal["rule", "crf", "transformer", "dictionary"] = "rule"


class OfferAttributes(BaseModel):
    """Offer-specific attributes stripped before Base Lookup (maps to *_offers tables)."""

    brand: str | None = None
    weight_g: float | None = Field(default=None, ge=0.0, description="Normalized weight in grams")
    volume_ml: float | None = Field(
        default=None, ge=0.0, description="Normalized volume in milliliters"
    )
    quantity_raw: str | None = Field(default=None, description="Original weight/volume string")
    size: str | None = None
    model: str | None = None
    extra: dict[str, str] = Field(default_factory=dict)


class OfferExtractionResult(BaseModel):
    """Output of Stage 2: Offer Extractor."""

    offer: OfferAttributes
    cleaned_text: str = Field(
        ...,
        description="Description with offer attributes removed, fed into Base Lookup",
    )
    spans: list[ExtractedSpan] = Field(default_factory=list)


class BaseRecord(BaseModel):
    """Canonical product entry stored in the domain's *_base table."""

    id: str
    domain: Domain
    product: str
    attributes: dict[str, str | None] = Field(
        default_factory=dict,
        description="Domain-specific base fields (e.g., preparation/form for food)",
    )
    canonical_text: str = Field(
        ...,
        description="Concatenated base representation indexed for Base Lookup",
    )
    status: BaseStatus = "verified"


class LookupCandidate(BaseModel):
    """Single candidate returned by Stage 3: Base Lookup."""

    base: BaseRecord
    score: float = Field(..., ge=0.0, le=1.0)


class BaseLookupResult(BaseModel):
    """Output of Stage 3: Base Lookup."""

    matched: bool
    threshold: float = Field(..., ge=0.0, le=1.0)
    best_match: LookupCandidate | None = None
    top_candidates: list[LookupCandidate] = Field(default_factory=list)


class CategorizationResponse(BaseModel):
    """Final output of the Categorization pipeline."""

    raw_text: str
    domain: Domain
    domain_confidence: float = Field(..., ge=0.0, le=1.0)
    cleaned_text: str
    base: BaseRecord
    offer: OfferAttributes
    lookup_matched: bool
    lookup_score: float = Field(..., ge=0.0, le=1.0)
    is_new_base: bool
