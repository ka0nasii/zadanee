"""Диагностика кодировок Unicode (Этап 7)."""
import csv
from typing import List


def read_names(file_path: str, encoding: str) -> List[str]:
    """Читает имена студентов из файла с явным указанием кодировки."""
    # Если кодировка utf-8, используем utf-8-sig для удаления BOM
    actual_encoding = 'utf-8-sig' if encoding == 'utf-8' else encoding
    with open(file_path, 'r', encoding=actual_encoding) as f:
        return [line.strip() for line in f if line.strip()]


def main():
    # Читаем оба файла с правильными кодировками
    cp1251_names = read_names('data/final/names_cp1251.txt', 'cp1251')
    utf8_names = read_names('data/final/names_utf8.txt', 'utf-8')

    print("=== Диагностика кодировок ===")
    print(f"Имена из CP1251: {cp1251_names}")
    print(f"Имена из UTF-8:  {utf8_names}")

    if cp1251_names == utf8_names:
        print("\nСписки имен полностью совпадают. Кодировки прочитаны верно.")
    else:
        print("\nСписки различаются. Ошибка в кодировке.")

    # Генерируем diagnostic_table.csv
    with open('diagnostic_table.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerow(['Файл', 'Кодировка', 'Первое имя', 'Количество имен'])
        writer.writerow(['names_cp1251.txt', 'cp1251', cp1251_names[0], len(cp1251_names)])
        writer.writerow(['names_utf8.txt', 'utf-8', utf8_names[0], len(utf8_names)])
    print("Таблица diagnostic_table.csv создана.")


if __name__ == '__main__':
    main()
