### user -> service
- upload bank statement
- add an expense

### service -> user
- get expense statistics by categories

# Basic structure
- **categorization** service (chooses a suitable category for an expense)
- **recognition** service (converts receipt or marketplace link/screenshot to expense format)
- **expenses** service (stores expenses)
- **analytics** service (provides cached analytics for expenses from its own expenses replica)

replicate bd from expenses for analytics
dwh???
debezium+kafka чтобы читать не * таблицу а журнал транзакций??