"""Модуль с параметризованными SQL-запросами."""
import sqlite3
from typing import List, Tuple


def get_enrollments_by_status(db_path: str, status: str) -> List[Tuple]:
    """Возвращает все заявки с заданным статусом (параметризованный запрос)."""
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute("SELECT * FROM enrollments WHERE status = ?", (status,))
        return cursor.fetchall()


def get_student_info(db_path: str, email: str) -> Tuple:
    """Возвращает информацию о студенте по его e-mail."""
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute("SELECT * FROM students WHERE student_email = ?", (email,))
        return cursor.fetchone()


def get_course_revenue(db_path: str) -> List[Tuple]:
    """Считает потенциальную выручку по каждому курсу (JOIN таблиц)."""
    query = """
        SELECT c.title, COUNT(e.enrollment_id) as total_enrollments,
               SUM(c.price_rub) as potential_revenue
        FROM courses c
        JOIN enrollments e ON c.course_code = e.course_code
        WHERE e.status = 'enrolled'
        GROUP BY c.course_code
        ORDER BY potential_revenue DESC
    """
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(query)
        return cursor.fetchall()
