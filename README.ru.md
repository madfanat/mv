# mv

[English](README.md) | **Русский**

> В разработке

**mv** — сервис для визуализации вашего образа жизни в любой точке мира, как если бы вы уже там жили.

## Что делает сервис

1. **Собирает ваши расходы** из банковских выписок, чеков, фотографий и карточек товаров.
2. **Строит ваш профиль** на основе образования, карьеры, навыков и предпочтений (климат, тип жилья — **что угодно**).
3. **Подбирает места для переезда** — или позволяет выбрать любую точку на карте и узнать, какой была бы ваша жизнь!

## Архитектура

| Модуль | Описание | Документация | Backend | ML |
| --- | --- | --- | --- | --- |
| **Expenses** | Учёт расходов | [docs/expenses.ru.md](docs/expenses.ru.md) | [src/expenses](src/expenses) | — |
| **Recognition** | Извлечение информации о товарах из банковских выписок, чеков, фото и карточек товаров | [docs/recognition.ru.md](docs/recognition.ru.md) | [src/recognition](src/recognition) | [ml/recognition](ml/recognition) |
| **Categorization** | Категоризация товаров для поиска цен и аналитики | [docs/categorization.ru.md](docs/categorization.ru.md) | [src/categorization](src/categorization) | [ml/categorization](ml/categorization) |
| **Profile** | Создание профиля пользователя | [docs/profile.ru.md](docs/profile.ru.md) | [src/profile](src/profile) | [ml/profile](ml/profile) |
| **Analytics** | Аналитика и оценка стоимости жизни в регионе | [docs/analytics.ru.md](docs/analytics.ru.md) | [src/analytics](src/analytics) | [ml/analytics](ml/analytics) |

```mermaid
  graph LR;
    expense_input["<b>Данные расходов</b><br/>банковские выписки, чеки, фото и карточки товаров"] --> recognition["<b>Recognition</b><br/>извлечение данных о товарах"];
    recognition --> categorization["<b>Categorization</b><br/>base + offers"];
    categorization --> expenses["<b>Expenses</b><br/>учёт личных расходов"];

    profile_input["<b>Данные профиля</b><br/>образование, карьера, навыки + предпочтения<br/>(свободный текст)"] --> profile["<b>Profile</b><br/>образование, карьера, навыки + предпочтения<br/>+ эмбеддинги"];

    expenses --> analytics["<b>Analytics</b><br/>визуализация образа жизни<br/>+ стоимость жизни<br/>+ ожидаемый доход<br/>+ рейтинг регионов"];
    profile --> analytics;
    geo[("<b>Данные по регионам</b><br/>актуальные и кэшированные цены, зарплаты, климат, профили городов и т.д.")] --> analytics;
```

## Репозиторий

```text
.
├── docs/       Документация
├── ml/         ML-модели, датасеты и инференс
├── obsidian/   База знаний
└── src/        Микросервисы
```

## Стек

* **Backend:** Go
* **Machine Learning:** Python, PyTorch, scikit-learn, Pandas, NumPy

## Лицензия

Исходный код распространяется под лицензией [Apache License 2.0](LICENSE).