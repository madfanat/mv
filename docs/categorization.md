# Categorization
A service that categorizes products from text descriptions.

## Datasets

Products are organized into datasets like food, clothes, footwear, electronics, and bills. Every domain is split into two linked tables:
- **`base`** — stores core product attributes (e.g., product type, preparation, material, season) and is the lookup target.
- **`offers`** — stores offer-specific attributes (e.g., brand, weight, size, price, and region).

## Use case

```mermaid
graph LR;
	user["<b>user</b><br/>product description<br/><br/>Форель радужная слабосолёная<br/>филе-ломтики Рыба 200 грамм Магнит"] --> domain_router["<b>domain router</b><br/>food, clothes, footwear,<br/>electronics, ..."];
	
	domain_router --> offer_extractor["<b>offer extractor</b><br/>extracts offer fields<br/><br/>brand: Магнит<br/>weight: 200 г"];
	
	offer_extractor --> |cleaned text| lookup["<b>base lookup</b><br/>entry in domain DB<br/>with confidence above threshold?"]; offer_extractor --> |offer fields| output;
	
	lookup --> |no| base_extractor["<b>base extractor</b><br/>extracts base fields<br/><br/>product: форель радужная<br/>preparation: слабосолёная<br/>form: филе-ломтики"];
	base_extractor -.-> |save new entry| db[("<b>base DB</b>")];
	db -.-> lookup;
	
	lookup --> |yes| output["<b>output</b><br/><b>base</b><br/>id: 1<br/>domain: food<br/>product: форель радужная<br/>preparation: слабосолёная<br/>form: филе-ломтики<br/><br/><b>offer</b><br/>base_id: 1<br/>brand: Магнит<br/>weight: 200 г"];
	base_extractor --> output;
```

## Drafts

### food

`food_base`

| id  | product            | preparation  | form         |
| --- | ------------------ | ------------ | ------------ |
| 1   | форель радужная    | слабосолёная | филе-ломтики |
| 2   | огурцы с цветочком | свежие       | цельные      |

`food_offers`

| id  | base_id | brand    | weight |
| --- | ------- | -------- | ------ |
| 1   | 1       | Магнит   | 200 г  |
| 2   | 2       | Вкусвилл | —      |

### clothes

`clothes_base`

| id  | product    | material | season    | gender |
| --- | ---------- | -------- | --------- | ------ |
| 1   | полупальто | шерсть   | демисезон | men    |

`clothes_offers`

| id  | base_id | brand | size  |
| --- | ------- | ----- | ----- |
| 1   | 1       | Grate | L INT |

### footwear

`footwear_base`

| id  | product   | season     | gender |
| --- | --------- | ---------- | ------ |
| 1   | кроссовки | утепленные | men    |

`footwear_offers`

| id  | base_id | brand    | model               | size   |
| --- | ------- | -------- | ------------------- | ------ |
| 1   | 1       | Columbia | Firecamp Fleece III | 42 RUS |
