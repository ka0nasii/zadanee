"""Исправленный модуль отчётности по заявкам на обучение."""
import sqlite3
from typing import List, Tuple, Dict, Any


def load_enrollments(db_path: str) -> List[Tuple[str, str, float]]:
    """Возвращает список кортежей (enrollment_id, status, duration_hours)."""
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute("SELECT enrollment_id, status, duration_hours FROM enrollments")
        return cursor.fetchall()


def average_duration(rows: List[Tuple[str, str, float]]) -> float:
    """Средняя трудоёмкость по всем записям. Игнорирует пустые значения и защищает от деления на ноль."""
    valid_hours = [hours for _, _, hours in rows if hours is not None]
    if not valid_hours:
        return 0.0
    return sum(valid_hours) / len(valid_hours)


def top_courses(rows: List[Tuple[str, Any]], limit: int = 3) -> List[Tuple[str, int]]:
    """Топ курсов по числу заявок. Возвращает по убыванию."""
    counts: Dict[str, int] = {}
    for row in rows:
        counts[row[0]] = counts.get(row[0], 0) + 1
    ordered = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
    return ordered[:limit]


def find_by_status(rows: List[Tuple], status: str) -> List[Tuple]:
    """Все заявки с заданным статусом. Не мутирует исходный список."""
    return [r for r in sorted(rows, key=lambda r: r[1]) if r[1] == status]


def report_line(enrollment_id: str, status: str) -> str:
    """Строка отчёта. Безопасная обработка None."""
    safe_id = str(enrollment_id) if enrollment_id is not None else "UNKNOWN"
    safe_status = str(status) if status is not None else "unknown"
    return f"Заявка {safe_id} в статусе {safe_status}"
