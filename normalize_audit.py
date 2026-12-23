"""Модуль нормализации грязного журнала действий операторов."""
import csv
import re


def normalize_log_line(line: str) -> str:
    """
    Нормализует строку лога:
    1. Убирает лишние пробелы и табуляции.
    2. Заменяет двойные запятые на одинарные.
    3. Приводит разные виды кавычек к единому стандарту (двойные кавычки ").
    """
    # 1. Убираем лишние пробелы (заменяем множественные на одинарные)
    line = re.sub(r'\s+', ' ', line).strip()

    # 2. Исправляем двойные запятые: ,, -> ,
    line = re.sub(r',+', ',', line)

    # 3. Нормализуем кавычки: заменяем «елочки» и одинарные на двойные
    line = line.replace('«', '"').replace('»', '"').replace("'", '"')

    # Убираем лишние пробелы вокруг запятых
    line = re.sub(r'\s*,\s*', ', ', line)

    return line


def main():
    input_file = 'data/final/audit_messy.log'
    output_file = 'before_after.csv'

    rows = []

    # Читаем исходный лог
    with open(input_file, 'r', encoding='utf-8') as f:
        for line in f:
            original = line.strip()
            if not original:
                continue
            normalized = normalize_log_line(original)
            rows.append({'before': original, 'after': normalized})

    # Сохраняем результат в CSV
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['before', 'after'])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Нормализация завершена. Обработано строк: {len(rows)}")
    print(f"Результат сохранен в {output_file}")


if __name__ == '__main__':
    main()
