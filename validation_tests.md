# Таблица Expected / Actual для тестов валидации (Этап 3)

| Входные данные | Ожидаемый результат (Expected) | Фактический результат (Actual) | Пройдено? |
| :--- | :--- | :--- | :--- |
| `ivanov@example.com` | True | True | Да |
| `invalid-email.com` | False | False | Да |
| `PY-100` | True | True | Да |
| `XX-999` | True | True | Да |
| `EDU-202610-0005` | True | True | Да |
| `EDU-2026AA-0016` | False | False | Да |

Код `XX-999` соответствует формату, поэтому валидатор возвращает True. Такого курса нет в справочнике `courses`, и заявку с ним отклоняет `etl_import.py`.
