"""Скрипт пакетной загрузки данных с демонстрацией commit и rollback."""
import sqlite3
import csv


def load_students(db_path: str, csv_path: str) -> None:
    """Загружает справочник студентов в БД."""
    with sqlite3.connect(db_path) as conn:
        with open(csv_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            # Используем executemany для пакетной вставки
            data = [(row['student_email'], row['full_name'], row['phone'], row['registered_date'])
                    for row in reader]
            conn.executemany(
                "INSERT OR IGNORE INTO students "
                "(student_email, full_name, phone, registered_date) "
                "VALUES (?, ?, ?, ?)",
                data
            )
        conn.commit()


def load_courses(db_path: str, csv_path: str) -> None:
    """Загружает справочник курсов в БД."""
    with sqlite3.connect(db_path) as conn:
        with open(csv_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            data = [(row['course_code'], row['title'], int(row['price_rub']), row['default_format'])
                    for row in reader]
            conn.executemany(
                "INSERT OR IGNORE INTO courses "
                "(course_code, title, price_rub, default_format) "
                "VALUES (?, ?, ?, ?)",
                data
            )
        conn.commit()


def demonstrate_transaction_rollback(db_path: str) -> None:
    """Доказывает, что при ошибке транзакция откатывается (rollback)."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    count_before = cursor.fetchone()[0]
    print(f"Студентов до транзакции: {count_before}")

    try:
        cursor.execute("BEGIN TRANSACTION")

        cursor.execute("INSERT INTO students (student_email, full_name) VALUES ('test1@example.com', 'Тестовый Студент 1')")
        print("Вставлен студент 1.")

        cursor.execute("INSERT INTO students (student_email, full_name) VALUES ('test2@example.com', 'Тестовый Студент 2')")
        print("Вставлен студент 2.")

        print("Попытка вставить дубликат (ожидаем ошибку)...")
        cursor.execute("INSERT INTO students (student_email, full_name) VALUES ('test1@example.com', 'Дубликат')")

        conn.commit()
        print("Транзакция завершена (commit).")

    except sqlite3.IntegrityError as e:
        print(f"Ошибка БД: {e}")
        print("Выполняем ROLLBACK (откат изменений)...")
        conn.rollback()

    finally:
        cursor.execute("SELECT COUNT(*) FROM students")
        count_after = cursor.fetchone()[0]
        print(f"Студентов после отката: {count_after}")

        if count_before == count_after:
            print("ДОКАЗАНО: Транзакция атомарна! Данные не изменились.")
        else:
            print("ОШИБКА: Транзакция не откатилась.")

        conn.close()


if __name__ == '__main__':
    print("Загрузка студентов...")
    load_students('edu.db', 'data/final/students.csv')

    print("Загрузка курсов...")
    load_courses('edu.db', 'data/final/courses.csv')

    print("\n--- Демонстрация атомарности транзакции ---")
    demonstrate_transaction_rollback('edu.db')
