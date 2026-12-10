# Categorization

[English](categorization.md) | **Русский**

Сервис для категоризации товаров по текстовому описанию.

- **Backend:** [src/categorization](../src/categorization)
- **ML:** [ml/categorization](../ml/categorization)

## Архитектура

```mermaid
  graph LR;
    input["<b>Входные данные</b><br/>описание товара<br/><br/>Форель радужная слабосолёная<br/>филе-ломтики Рыба 200 грамм Магнит"] --> domain_router["<b>Определитель домена</b><br/>продукты, одежда, обувь, электроника, ..."];

    domain_router --> offer_extractor["<b>Экстрактор предложения</b><br/>извлекает поля предложения<br/><br/>brand: Магнит<br/>weight: 200 г"];

    offer_extractor --> |очищенный текст| lookup["<b>Base lookup</b><br/>есть совпадение выше порога?"];
    offer_extractor --> |поля offer| output;

    lookup --> |нет| base_extractor["<b>Экстрактор базы</b><br/>извлекает поля base<br/><br/>product: форель радужная<br/>preparation: слабосолёная<br/>form: филе-ломтики"];
    base_extractor -.-> |создать новую запись| db[("<b>Base</b>")];
    db -.-> lookup;

    lookup --> |да| output["<b>Вывод</b><br/><b>base</b><br/>id: 1<br/>domain: food<br/>product: форель радужная<br/>preparation: слабосолёная<br/>form: филе-ломтики<br/><br/><b>offer</b><br/>base_id: 1<br/>brand: Магнит<br/>weight: 200 г"];
    base_extractor --> output;
```

## Модель данных

Товары разделены на датасеты: продукты питания, одежда, обувь, электроника и т.д. Каждый датасет состоит из двух связанных таблиц:

- **`base`** — основные свойства товара для поиска (например: тип товара, способ приготовления, материал, сезон).
- **`offers`** — свойства конкретного предложения (например: бренд, вес, размер, цена и регион).

### Наброски

#### Продукты питания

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

#### Одежда

`clothes_base`

| id | product | material | season | gender |
| --- | --- | --- | --- | --- |
| 1 | полупальто | шерсть | демисезон | men |

`clothes_offers`

| id | base_id | brand | size |
| --- | --- | --- | --- |
| 1 | 1 | Grate | L INT |

#### Обувь

`footwear_base`

| id | product | season | gender |
| --- | --- | --- | --- |
| 1 | кроссовки | утепленные | men |

`footwear_offers`

| id | base_id | brand | model | size |
| --- | --- | --- | --- | --- |
| 1 | 1 | Columbia | Firecamp Fleece III | 42 RUS |
