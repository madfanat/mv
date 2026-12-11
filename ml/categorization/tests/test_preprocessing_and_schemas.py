"""Unit tests for schemas and Russian text preprocessing."""

from categorization_ml.config import load_config
from categorization_ml.preprocessing import (
    clean_unicode,
    normalize_for_ml,
    normalize_preserve_case,
    tokenize_simple,
)
from categorization_ml.schemas import (
    BaseRecord,
    CategorizationRequest,
    CategorizationResponse,
    OfferAttributes,
)


def test_clean_unicode_handles_nbsp_and_dashes() -> None:
    raw = "Форель\xa0радужная — филе–ломтики  200 г"
    assert clean_unicode(raw) == "Форель радужная - филе-ломтики 200 г"


def test_normalize_preserve_case_splits_glued_units_and_keeps_brands() -> None:
    raw = "Форель радужная слабосолёная 200г Магнит 0,5л"
    assert normalize_preserve_case(raw) == "Форель радужная слабосолёная 200 г Магнит 0.5 л"


def test_normalize_for_ml_replaces_yo_and_preserves_hyphenated_words() -> None:
    raw = "Форель радужная слабосолёная филе-ломтики (Рыба) 200г — Магнит!"
    expected = "форель радужная слабосоленая филе-ломтики рыба 200 г магнит"
    assert normalize_for_ml(raw) == expected


def test_tokenize_simple_handles_empty_and_normal_text() -> None:
    assert tokenize_simple("   ") == []
    assert tokenize_simple("Молоко 3,2% 1л") == ["молоко", "3.2%", "1", "л"]


def test_schemas_match_docs_example() -> None:
    req = CategorizationRequest(
        text="Форель радужная слабосолёная филе-ломтики Рыба 200 грамм Магнит"
    )
    base = BaseRecord(
        id="food-1",
        domain="food",
        product="форель радужная",
        attributes={"preparation": "слабосолёная", "form": "филе-ломтики"},
        canonical_text="форель радужная слабосоленая филе-ломтики",
    )
    offer = OfferAttributes(brand="Магнит", weight_g=200.0, quantity_raw="200 грамм")
    resp = CategorizationResponse(
        raw_text=req.text,
        domain="food",
        domain_confidence=0.98,
        cleaned_text="форель радужная слабосоленая филе-ломтики рыба",
        base=base,
        offer=offer,
        lookup_matched=True,
        lookup_score=0.91,
        is_new_base=False,
    )
    assert resp.domain == "food"
    assert resp.base.product == "форель радужная"
    assert resp.offer.weight_g == 200.0


def test_load_config_reads_domains_yaml() -> None:
    cfg = load_config()
    assert set(cfg.domains.keys()) >= {"food", "clothes", "footwear", "electronics"}
    assert "preparation" in cfg.domains["food"].base_fields
    assert 0.0 < cfg.domains["food"].lookup_threshold < 1.0
