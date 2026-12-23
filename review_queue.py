"""
Модуль очереди проверки заявок.
Содержит две эквивалентные реализации пайплайна обработки.
Исходные данные не мутируются.
"""
import csv
from collections import Counter, defaultdict, deque
from typing import List, Dict, Tuple, Any


def load_data(filepath: str) -> List[Dict[str, str]]:
    """Загружает данные из CSV файла в список словарей, очищая ключи от пробелов и BOM."""
    with open(filepath, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        clean_rows = []
        for row in reader:
            # Пропускаем пустые строки или строки с None-ключами
            if None in row or not row:
                continue
            # Очищаем ключи от лишних пробелов
            clean_row = {k.strip(): v for k, v in row.items() if k is not None}
            clean_rows.append(clean_row)
        return clean_rows


def pipeline_1_comprehension(rows: List[Dict[str, str]]) -> Tuple[List[Dict], Dict, List]:
    """
    Первая реализация через list comprehension и Counter/defaultdict.
    Возвращает: (очередь на проверку, статистика по статусам, топ курсов).
    """
    # 1. Отбираем заявки, требующие проверки (on_review)
    review_queue = [row for row in rows if row['status'] == 'on_review']

    # 2. Считаем статистику по всем статусам (Counter)
    status_counts = Counter(row['status'] for row in rows)

    # 3. Собираем курсы для заявок на проверке (defaultdict)
    courses_by_status = defaultdict(list)
    for row in rows:
        courses_by_status[row['status']].append(row['course_code'])

    return review_queue, dict(status_counts), courses_by_status['on_review']


def pipeline_2_functional(rows: List[Dict[str, str]]) -> Tuple[List[Dict], Dict, List]:
    """
    Вторая реализация через filter, map и lambda (функциональный стиль).
    Возвращает то же самое, что и pipeline_1.
    """
    # 1. Отбираем заявки на проверку через filter
    review_queue = list(filter(lambda row: row['status'] == 'on_review', rows))

    # 2. Считаем статусы через map и Counter
    statuses = map(lambda row: row['status'], rows)
    status_counts = Counter(statuses)

    # 3. Собираем курсы на проверке через filter и map
    review_courses = list(map(
        lambda row: row['course_code'],
        filter(lambda row: row['status'] == 'on_review', rows)
    ))

    return review_queue, dict(status_counts), review_courses


def main():
    """Главная функция для демонстрации работы и проверки эквивалентности."""
    filepath = 'data/final/enrollments_raw.csv'

    # Загружаем исходные данные
    raw_data = load_data(filepath)
    # Делаем копию для проверки мутации
    raw_data_copy = [row.copy() for row in raw_data]

    # Запускаем оба пайплайна
    q1, stats1, courses1 = pipeline_1_comprehension(raw_data)
    q2, stats2, courses2 = pipeline_2_functional(raw_data)

    # Проверка эквивалентности
    print("--- Проверка эквивалентности пайплайнов ---")
    print(f"Очереди совпадают: {q1 == q2}")
    print(f"Статистика совпадает: {stats1 == stats2}")
    print(f"Список курсов совпадает: {courses1 == courses2}")

    # Проверка отсутствия мутации
    print(f"\nИсходные данные не изменились: {raw_data == raw_data_copy}")

    # Демонстрация работы deque
    print("\n--- Очередь на проверку (deque) ---")
    dq = deque(q1)
    while dq:
        item = dq.popleft()  # Берем с левого края
        print(f"На проверке: {item['enrollment_id']} ({item['course_code']})")

    # Вывод статистики
    print(f"\n--- Статистика по статусам ---")
    for status, count in stats1.items():
        print(f"{status}: {count}")


if __name__ == '__main__':
    main()
