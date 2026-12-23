# Описание схемы базы данных (edu.db)

В ходе выполнения Этапа 4 была спроектирована и создана реляционная база данных SQLite, состоящая из трёх таблиц:

1. **students** (Справочник студентов):
   - `student_email` (TEXT, PRIMARY KEY) — уникальный e-mail студента.
   - `full_name` (TEXT, NOT NULL) — ФИО.
   - `phone` (TEXT) — контактный телефон.
   - `registered_date` (TEXT) — дата регистрации.

2. **courses** (Справочник курсов):
   - `course_code` (TEXT, PRIMARY KEY) — уникальный код курса (например, PY-100).
   - `title` (TEXT, NOT NULL) — название курса.
   - `price_rub` (INTEGER) — стоимость обучения.
   - `default_format` (TEXT) — формат по умолчанию (online/offline).

3. **enrollments** (Заявки на обучение):
   - `enrollment_id` (TEXT, PRIMARY KEY) — уникальный идентификатор заявки.
   - `student_email` (TEXT, FOREIGN KEY) — ссылается на таблицу `students`.
   - `course_code` (TEXT, FOREIGN KEY) — ссылается на таблицу `courses`.
   - `status`, `created_date`, `duration_hours`, `format` — данные заявки.

## Связи (внешние ключи)

Таблица `enrollments` связана с `students` по полю `student_email` и с `courses` по полю `course_code`. Это обеспечивает целостность данных: нельзя добавить заявку от несуществующего студента или на несуществующий курс. В SQLite проверка внешних ключей по умолчанию выключена, поэтому `etl_import.py` включает её командой `PRAGMA foreign_keys = ON`.
