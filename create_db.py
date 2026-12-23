"""Скрипт создания схемы базы данных SQLite для платформы НОРД-Класс."""
import sqlite3


def create_schema(db_path: str = 'edu.db') -> None:
    """Создает таблицы в базе данных, если они еще не существуют."""
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                student_email TEXT PRIMARY KEY,
                full_name TEXT NOT NULL,
                phone TEXT,
                registered_date TEXT
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS courses (
                course_code TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                price_rub INTEGER,
                default_format TEXT
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS enrollments (
                enrollment_id TEXT PRIMARY KEY,
                student_email TEXT,
                course_code TEXT,
                status TEXT,
                created_date TEXT,
                duration_hours REAL,
                format TEXT,
                FOREIGN KEY (student_email) REFERENCES students(student_email),
                FOREIGN KEY (course_code) REFERENCES courses(course_code)
            )
        ''')
        conn.commit()
        print("Схема базы данных успешно создана (или уже существует).")


if __name__ == '__main__':
    create_schema()
