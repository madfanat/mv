"""Text preprocessing utilities for Russian/multilingual product descriptions.

Why we separate `normalize_for_ml` from `normalize_preserve_case`:
- For **TF-IDF / BM25 / Base Lookup**, lowercasing + replacing `ё -> е` reduces vocabulary
  fragmentation (e.g., "слабосолёная" and "слабосоленая" map to the exact same token).
- For **NER / Brand extraction (Offer Extractor)**, capitalization is one of the strongest
  features ("Магнит", "Columbia", "iPhone"), so we clean Unicode/whitespace without lowercasing.
"""

from __future__ import annotations

import re
import unicodedata

# Match a number glued directly to Russian/Latin unit letters, e.g. "200г", "0.5л", "1,5кг", "250ml"
_NUMBER_UNIT_GLUE_RE = re.compile(
    r"(?P<num>\d+(?:[.,]\d+)?)\s*(?P<unit>кг|гр|г|мг|мл|л|шт|см|мм|gb|tb|ml|kg|g|l)\b",
    flags=re.IGNORECASE,
)

# Normalize decimal commas inside numbers: "0,5" -> "0.5"
_DECIMAL_COMMA_RE = re.compile(r"(?<=\d),(?=\d)")

# Collapse any sequence of whitespace (including non-breaking spaces) into a single space
_MULTISPACE_RE = re.compile(r"\s+")

# Keep letters (Cyrillic/Latin), digits, hyphens inside words, dots inside decimals, slashes
_NON_WORD_NOISE_RE = re.compile(r"[^\w\s./%-]", flags=re.UNICODE)


def clean_unicode(text: str) -> str:
    """Apply NFKC normalization and collapse irregular whitespace.

    NFKC turns receipts/HTML quirks like non-breaking spaces (`\\xa0`), full-width digits,
    or weird ligatures into standard characters.
    """
    normalized = unicodedata.normalize("NFKC", text)
    # Replace typographic dashes (en-dash, em-dash, minus) with ASCII hyphen
    normalized = normalized.replace("–", "-").replace("—", "-").replace("−", "-")
    return _MULTISPACE_RE.sub(" ", normalized).strip()


def normalize_preserve_case(text: str) -> str:
    """Clean noise while preserving casing (for NER / brand / model extraction)."""
    cleaned = clean_unicode(text)
    cleaned = _DECIMAL_COMMA_RE.sub(".", cleaned)
    cleaned = _NUMBER_UNIT_GLUE_RE.sub(r"\g<num> \g<unit>", cleaned)
    return _MULTISPACE_RE.sub(" ", cleaned).strip()


def normalize_for_ml(text: str, *, replace_yo: bool = True, strip_noise: bool = True) -> str:
    """Normalize text for TF-IDF, classification, and Base Lookup matching.

    Args:
        text: Raw product title or description.
        replace_yo: Replace Russian `ё` with `е` (strongly recommended for Russian NLP).
        strip_noise: Remove noisy punctuation while preserving decimals, hyphens, and slashes.
    """
    cleaned = normalize_preserve_case(text).lower()
    if replace_yo:
        cleaned = cleaned.replace("ё", "е")
    if strip_noise:
        cleaned = _NON_WORD_NOISE_RE.sub(" ", cleaned)
        # Strip standalone punctuation tokens like " - " while keeping "филе-ломтики"
        cleaned = re.sub(r"(?<!\w)-(?!\w)", " ", cleaned)
    return _MULTISPACE_RE.sub(" ", cleaned).strip()


def tokenize_simple(text: str) -> list[str]:
    """Whitespace tokenizer on ML-normalized text (fast baseline tokenizer)."""
    normalized = normalize_for_ml(text)
    if not normalized:
        return []
    return normalized.split(" ")
