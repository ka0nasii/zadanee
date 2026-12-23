"""ETL-конвейер: Извлечение (CSV) -> Валидация -> Загрузка (SQLite)."""
import csv
import sqlite3
from validators import validate_email, validate_course_code, validate_enrollment_id


def load_known_keys(db_path: str):
    """Возвращает множества e-mail студентов и кодов курсов из справочников БД."""
    with sqlite3.connect(db_path) as conn:
        students = {r[0] for r in conn.execute("SELECT student_email FROM students")}
        courses = {r[0] for r in conn.execute("SELECT course_code FROM courses")}
    return students, courses


def extract_and_validate(csv_path: str, known_students: set, known_courses: set):
    """Читает CSV, валидирует строки и разделяет их на валидные и отклоненные."""
    valid_rows = []
    rejected_rows = []
    seen_ids = set()

    with open(csv_path, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if None in row or not row:
                continue

            enrollment_id = row.get('enrollment_id', '')
            email = row.get('student_email', '')
            course_code = row.get('course_code', '')
            duration_hours = row.get('duration_hours', '')

            # 1. Валидация ID заявки
            if not validate_enrollment_id(enrollment_id):
                rejected_rows.append({**row, 'rejection_reason': 'Невалидный ID заявки'})
                continue

            # 2. Валидация e-mail
            if not validate_email(email):
                rejected_rows.append({**row, 'rejection_reason': 'Невалидный e-mail'})
                continue

            # 3. Валидация кода курса
            if not validate_course_code(course_code):
                rejected_rows.append({**row, 'rejection_reason': 'Невалидный код курса (не соответствует формату)'})
                continue

            # 4. Проверка длительности (должна быть больше 0)
            try:
                hours = float(duration_hours)
                if hours <= 0:
                    rejected_rows.append({**row, 'rejection_reason': 'Отрицательная или нулевая длительность'})
                    continue
            except ValueError:
                rejected_rows.append({**row, 'rejection_reason': 'Длительность не является числом'})
                continue

            # 5. Проверка по справочникам (ссылочная целостность)
            if email not in known_students:
                rejected_rows.append({**row, 'rejection_reason': 'Студент отсутствует в справочнике'})
                continue

            if course_code not in known_courses:
                rejected_rows.append({**row, 'rejection_reason': 'Курс отсутствует в справочнике'})
                continue

            # 6. Проверка на дубликат внутри файла
            if enrollment_id in seen_ids:
                rejected_rows.append({**row, 'rejection_reason': 'Дубликат ID заявки'})
                continue
            seen_ids.add(enrollment_id)

            # Если все проверки пройдены
            row['duration_hours'] = hours  # Сохраняем как float
            valid_rows.append(row)

    return valid_rows, rejected_rows


def load_to_db(db_path: str, valid_rows: list):
    """Загружает валидные строки в базу данных."""
    with sqlite3.connect(db_path) as conn:
        # В SQLite проверка внешних ключей по умолчанию выключена
        conn.execute("PRAGMA foreign_keys = ON")
        data = [(r['enrollment_id'], r['student_email'], r['course_code'],
                 r['status'], r['created_date'], r['duration_hours'], r['format'])
                for r in valid_rows]

        # Используем INSERT OR IGNORE, чтобы повторный запуск не создавал дублей
        conn.executemany('''
            INSERT OR IGNORE INTO enrollments
            (enrollment_id, student_email, course_code, status, created_date, duration_hours, format)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', data)
        conn.commit()


def save_rejected(rejected_rows: list, output_path: str):
    """Сохраняет отклоненные строки с указанием причины."""
    if not rejected_rows:
        return

    fieldnames = list(rejected_rows[0].keys())
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rejected_rows)


def main():
    csv_path = 'data/final/enrollments_raw.csv'
    db_path = 'edu.db'

    print("Извлечение и валидация данных...")
    valid_rows, rejected_rows = extract_and_validate(csv_path, *load_known_keys(db_path))

    print(f"Валидных строк: {len(valid_rows)}")
    print(f"Отклоненных строк: {len(rejected_rows)}")

    print("Загрузка валидных строк в БД...")
    load_to_db(db_path, valid_rows)

    print("Сохранение отклоненных строк...")
    save_rejected(rejected_rows, 'rejected_enrollments.csv')

    # Генерируем текстовый отчет
    with open('etl_report.txt', 'w', encoding='utf-8') as f:
        f.write("=== ОТЧЕТ О РАБОТЕ ETL-КОНВЕЙЕРА ===\n")
        f.write(f"Всего обработано: {len(valid_rows) + len(rejected_rows)}\n")
        f.write(f"Успешно загружено: {len(valid_rows)}\n")
        f.write(f"Отклонено: {len(rejected_rows)}\n")
        f.write("\nПричины отклонения:\n")
        for r in rejected_rows:
            f.write(f"- {r['enrollment_id']}: {r['rejection_reason']}\n")

    print("ETL завершен. Отчет сохранен в etl_report.txt")


if __name__ == '__main__':
    main()
