"""Главный скрипт для запуска всего ETL-конвейера с подтверждением шагов."""
import subprocess
import sys
import time


def ask_to_continue(description: str) -> None:
    """Спрашивает пользователя, продолжать ли выполнение."""
    while True:
        try:
            answer = input(f"\nПерейти к следующему шагу: '{description}'? (y/n): ").strip().lower()
            if answer in ['y', 'yes', 'н', 'да']:
                break
            elif answer in ['n', 'no', 'т', 'нет']:
                print("Выполнение остановлено пользователем.")
                sys.exit(0)
            else:
                print("Пожалуйста, введите 'y' (да) или 'n' (нет).")
        except KeyboardInterrupt:
            print("\nВыполнение прервано (Ctrl+C).")
            sys.exit(0)


def run_script(script_name: str, description: str) -> None:
    """Запускает указанный Python-скрипт и выводит его статус."""
    print(f"\n{'='*60}")
    print(f"ЗАПУСК: {description} ({script_name})")
    print(f"{'='*60}")

    start_time = time.time()
    result = subprocess.run([sys.executable, script_name], capture_output=False, text=True)

    if result.returncode == 0:
        print(f"УСПЕШНО завершено за {time.time() - start_time:.2f} сек.")
    else:
        print(f"ОШИБКА при выполнении {script_name}! Код возврата: {result.returncode}")
        print("Конвейер остановлен из-за ошибки.")
        sys.exit(1)


def main():
    print("ЗАПУСК ПОЛНОГО КОНВЕЙЕРА edu_pipeline")
    print("Вы можете прервать выполнение в любой момент, введя 'n' или нажав Ctrl+C.\n")
    pipeline = [
        ("review_queue.py", "Очередь проверки заявок (Этап 2)"),
        ("normalize_audit.py", "Нормализация журнала (Этап 3)"),
        ("create_db.py", "Создание схемы БД (Этап 4)"),
        ("batch_load.py", "Загрузка студентов и тест транзакций (Этап 4)"),
        ("etl_import.py", "ETL-конвейер заявок (Этап 5)"),
        ("export_data.py", "Экспорт в JSON/XML (Этап 5)"),
        ("demo.py", "Демонстрация класса Enrollment (Этап 6)"),
        ("unicode_diagnostics.py", "Диагностика кодировок (Этап 7)"),
        ("python -m unittest discover -v", "Запуск всех модульных тестов (Этап 7)")
    ]
    for i, (script, desc) in enumerate(pipeline):
        if i == 0:
            print(f"Начинаем с первого шага: {desc}")
        else:
            ask_to_continue(desc)
        if script.startswith("python "):
            print(f"\n{'='*60}")
            print(f"ЗАПУСК: {desc} ({script})")
            print(f"{'='*60}")
            result = subprocess.run(script.split(), capture_output=False, text=True)
            if result.returncode != 0:
                print("ОШИБКА в тестах!")
                sys.exit(1)
            print("ТЕСТЫ ПРОЙДЕНЫ.")
        else:
            run_script(script, desc)

    print(f"\n{'='*60}")
    print("ВЕСЬ КОНВЕЙЕР УСПЕШНО ВЫПОЛНЕН")
    print(f"{'='*60}")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nВыполнение конвейера принудительно прервано (Ctrl+C).")
        sys.exit(0)
