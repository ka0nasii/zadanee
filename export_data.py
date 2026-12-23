"""Экспорт агрегированных данных в JSON и XML с защитой от ошибок."""
import sqlite3
import json
import xml.etree.ElementTree as ET
from datetime import datetime


def get_aggregates(db_path: str):
    """Собирает статистику по курсам для выгрузки."""
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute('''
            SELECT course_code, COUNT(*) as total_enrollments, SUM(duration_hours) as total_hours
            FROM enrollments
            WHERE status IN ('enrolled', 'completed')
            GROUP BY course_code
        ''')
        rows = cursor.fetchall()
        return [{"course_code": r[0], "total_enrollments": r[1], "total_hours": r[2]} for r in rows]


def export_to_json(data: list, filepath: str):
    """Экспорт в JSON."""
    report = {"generated_at": datetime.now().isoformat(), "data": data}
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(report, f, ensure_ascii=False, indent=4)


def export_to_xml(data: list, filepath: str):
    """Экспорт в XML."""
    root = ET.Element("report")
    ET.SubElement(root, "generated_at").text = datetime.now().isoformat()
    items = ET.SubElement(root, "courses")
    for item in data:
        course = ET.SubElement(items, "course")
        ET.SubElement(course, "code").text = item["course_code"]
        ET.SubElement(course, "enrollments").text = str(item["total_enrollments"])
        ET.SubElement(course, "hours").text = str(item["total_hours"])

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(filepath, encoding="utf-8", xml_declaration=True)


def safe_parse_external_api(filepath: str):
    """Безопасная обработка внешнего ответа (проверка, что это JSON, а не HTML)."""
    # utf-8-sig убирает BOM, иначе проверка на '<' не сработает
    with open(filepath, 'r', encoding='utf-8-sig') as f:
        content = f.read()

    # Проверяем, не начинается ли текст с HTML-тега
    if content.strip().startswith('<'):
        print(f"ВНИМАНИЕ: Файл {filepath} содержит HTML, а не JSON. Пропускаем.")
        return None

    try:
        return json.loads(content)
    except json.JSONDecodeError:
        print(f"ОШИБКА: Невалидный JSON в {filepath}.")
        return None


if __name__ == '__main__':
    data = get_aggregates('edu.db')

    # Выгрузка
    export_to_json(data, 'report.json')
    export_to_xml(data, 'report.xml')
    print("Выгрузка в report.json и report.xml завершена.")

    # Проверка внешнего ответа
    print("\n--- Тест обработки внешних данных ---")
    safe_parse_external_api('data/final/api_response_error.html')
