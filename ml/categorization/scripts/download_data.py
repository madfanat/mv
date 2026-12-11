from __future__ import annotations

import argparse
import time
from pathlib import Path
from typing import Any

import httpx
import pandas as pd

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
OFF_SEARCH_URL = "https://ru.openfoodfacts.org/api/v2/search"
USER_AGENT = "mv-categorization-ml/0.1 (learning-project; https://github.com/madfanat/mv)"


def fetch_openfoodfacts_ru(
    *,
    pages: int = 10,
    page_size: int = 100,
    delay_s: float = 0.6,
) -> pd.DataFrame:
    """Fetch Russian food products from the OpenFoodFacts v2 Search API."""
    rows: list[dict[str, Any]] = []
    fields = ",".join(
        [
            "code",
            "product_name",
            "product_name_ru",
            "generic_name_ru",
            "brands",
            "quantity",
            "categories_tags",
        ]
    )

    with httpx.Client(headers={"User-Agent": USER_AGENT}, timeout=30.0) as client:
        for page in range(1, pages + 1):
            params = {
                "countries_tags_en": "russia",
                "page_size": page_size,
                "page": page,
                "fields": fields,
                "sort_by": "unique_scans_n",
            }
            resp = client.get(OFF_SEARCH_URL, params=params)
            resp.raise_for_status()
            products = resp.json().get("products", [])
            if not products:
                break

            for item in products:
                name = (item.get("product_name_ru") or item.get("product_name") or "").strip()
                if not name:
                    continue
                brand = (item.get("brands") or "").strip()
                quantity = (item.get("quantity") or "").strip()

                # Synthesize realistic card/receipt text combining name + quantity + brand
                parts = [name]
                if quantity and quantity.lower() not in name.lower():
                    parts.append(quantity)
                if brand and brand.lower() not in name.lower():
                    parts.append(brand.split(",")[0].strip())

                rows.append(
                    {
                        "code": str(item.get("code", "")),
                        "domain": "food",
                        "raw_text": " ".join(parts),
                        "product_name": name,
                        "brand": brand.split(",")[0].strip() if brand else None,
                        "quantity": quantity or None,
                        "categories_tags": item.get("categories_tags") or [],
                        "source": "openfoodfacts_ru",
                    }
                )

            print(f"[OpenFoodFacts RU] page {page}/{pages} -> total rows: {len(rows)}")
            if page < pages:
                time.sleep(delay_s)

    df = pd.DataFrame(rows)
    if not df.empty:
        df = df.drop_duplicates(subset=["raw_text"]).reset_index(drop=True)
    return df


def main() -> None:
    parser = argparse.ArgumentParser(description="Download Russian product datasets.")
    parser.add_argument("--food-pages", type=int, default=10, help="Pages to fetch from OFF RU")
    parser.add_argument("--page-size", type=int, default=100, help="Products per page (max 100)")
    args = parser.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    food_df = fetch_openfoodfacts_ru(pages=args.food_pages, page_size=args.page_size)
    out_path = RAW_DIR / "openfoodfacts_ru.parquet"
    food_df.to_parquet(out_path, index=False)
    print(f"Saved {len(food_df)} unique Russian food products -> {out_path}")


if __name__ == "__main__":
    main()
