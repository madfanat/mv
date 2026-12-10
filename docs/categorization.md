# Categorization

**English** | [Русский](categorization.ru.md)

A service that categorizes products from text descriptions.

- **Backend:** [src/categorization](../src/categorization)
- **ML:** [ml/categorization](../ml/categorization)

## Architecture

```mermaid
  graph LR;
    input["<b>Input</b><br/>product description<br/><br/>Форель радужная слабосолёная<br/>филе-ломтики Рыба 200 грамм Магнит"] --> domain_router["<b>Domain router</b><br/>food, clothes, footwear, electronics, ..."];

    domain_router --> offer_extractor["<b>Offer extractor</b><br/>extracts offer fields<br/><br/>brand: Магнит<br/>weight: 200 г"];

    offer_extractor --> |cleaned text| lookup["<b>Base lookup</b><br/>match above threshold?"];
    offer_extractor --> |offer fields| output;

    lookup --> |no| base_extractor["<b>Base extractor</b><br/>extracts base fields<br/><br/>product: форель радужная<br/>preparation: слабосолёная<br/>form: филе-ломтики"];
    base_extractor -.-> |save new entry| db[("<b>Base</b>")];
    db -.-> lookup;

    lookup --> |yes| output["<b>Output</b><br/><b>base</b><br/>id: 1<br/>domain: food<br/>product: форель радужная<br/>preparation: слабосолёная<br/>form: филе-ломтики<br/><br/><b>offer</b><br/>base_id: 1<br/>brand: Магнит<br/>weight: 200 г"];
    base_extractor --> output;
```

## Data Model

Products are organized into datasets like food, clothes, footwear and electronics. Every dataset is split into two linked tables:

- **`base`** — core product attributes used as the lookup target (e.g., product type, preparation, material, season).
- **`offers`** — offer-specific attributes (e.g., brand, weight, size, price, and region).

### Drafts

#### Food

`food_base`

| id | product | preparation | form |
| --- | --- | --- | --- |
| 1 | форель радужная | слабосолёная | филе-ломтики |
| 2 | огурцы с цветочком | свежие | цельные |

`food_offers`

| id | base_id | brand | weight |
| --- | --- | --- | --- |
| 1 | 1 | Магнит | 200 г |
| 2 | 2 | Вкусвилл | — |

#### Clothes

`clothes_base`

| id | product | material | season | gender |
| --- | --- | --- | --- | --- |
| 1 | полупальто | шерсть | демисезон | men |

`clothes_offers`

| id | base_id | brand | size |
| --- | --- | --- | --- |
| 1 | 1 | Grate | L INT |

#### Footwear

`footwear_base`

| id | product | season | gender |
| --- | --- | --- | --- |
| 1 | кроссовки | утепленные | men |

`footwear_offers`

| id | base_id | brand | model | size |
| --- | --- | --- | --- | --- |
| 1 | 1 | Columbia | Firecamp Fleece III | 42 RUS |