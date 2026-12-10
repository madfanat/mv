# mv

**English** | [Русский](README.ru.md)

> Work in progress

**mv** is a service that visualizes your lifestyle anywhere in the world — just as if you already lived there.

## What It Does

1. **Collects your expenses** from bank statements, receipts, photos and listings.
2. **Builds your profile** based on your education, career, skills and preferences (climate, housing type, **anything**).
3. **Suggests places to move** — or lets you pick any point on the map to see what living there would look like!

## Architecture

| Module | Description | Docs | Backend | ML |
| --- | --- | --- | --- | --- |
| **Expenses** | Expense tracking | [docs/expenses.md](docs/expenses.md) | [src/expenses](src/expenses) | — |
| **Recognition** | Extracting product information from bank statements, receipts, photos and listings | [docs/recognition.md](docs/recognition.md) | [src/recognition](src/recognition) | [ml/recognition](ml/recognition) |
| **Categorization** | Product categorization for price lookup and analytics | [docs/categorization.md](docs/categorization.md) | [src/categorization](src/categorization) | [ml/categorization](ml/categorization) |
| **Profile** | User profile building | [docs/profile.md](docs/profile.md) | [src/profile](src/profile) | [ml/profile](ml/profile) |
| **Analytics** | Analytics and regional cost of living estimation | [docs/analytics.md](docs/analytics.md) | [src/analytics](src/analytics) | [ml/analytics](ml/analytics) |

```mermaid
  graph LR;
    expense_input["<b>Expense input</b><br/>bank statements, receipts, photos and listings"] --> recognition["<b>Recognition</b><br/>extract product information"];
    recognition --> categorization["<b>Categorization</b><br/>base + offers"];
    categorization --> expenses["<b>Expenses</b><br/>personal expense tracking"];

    profile_input["<b>Profile input</b><br/>education, career, skills + preferences<br/>(free text)"] --> profile["<b>Profile</b><br/>education, career, skills + preferences<br/>+ embeddings"];

    expenses --> analytics["<b>Analytics</b><br/>lifestyle visualization<br/>+ cost of living<br/>+ expected income<br/>+ region ranking"];
    profile --> analytics;
    geo[("<b>Regional data</b><br/>live and cached prices, salaries, climate, city profiles, etc.")] --> analytics;
```

## Repository

```text
.
├── docs/       Specifications
├── ml/         ML models, datasets and inference
├── obsidian/   Knowledge base
└── src/        Microservices
```

## Stack

* **Backend:** Go
* **Machine Learning:** Python, PyTorch, scikit-learn, Pandas, NumPy

## License

The source code is licensed under the [Apache License 2.0](LICENSE).
