# mv

> Work in progress

**mv** is a service that visualizes your lifestyle anywhere in the world — just as if you already lived there.

## What It Does

1. **Collects your expenses** from bank statements, receipts and bills.
2. **Builds your profile** based on your education, career, skills and preferences (climate, housing type, **anything**).
3. **Suggests places to move** — or lets you pick any point on the map to see what living there would look like!

## Architecture

| Module | Description | Docs | Backend | ML |
| --- | --- | --- | --- | --- |
| **Expenses** | Expense tracking | [docs/expenses.md](docs/expenses.md) | [src/expenses](src/expenses) | — |
| **Recognition** | Extracting product information from receipts, photos and listings | [docs/recognition.md](docs/recognition.md) | [src/recognition](src/recognition) | [ml/recognition](ml/recognition) |
| **Categorization** | Product categorization for price lookup and analytics | [docs/categorization.md](docs/categorization.md) | [src/categorization](src/categorization) | [ml/categorization](ml/categorization) |
| **Analytics** | Analytics and regional cost-of-living estimation | [docs/analytics.md](docs/analytics.md) | [src/analytics](src/analytics) | — |

## Repository Structure

```text
.
├── docs/   Specifications
├── ml/     ML models, datasets and inference
└── src/    Backend microservices
```

## Stack

* **Backend:** Go
* **Machine Learning:** Python, PyTorch, scikit-learn, Pandas, NumPy

## License

The source code is licensed under the [Apache License 2.0](LICENSE.md).