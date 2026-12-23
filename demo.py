"""Демонстрация работы класса Enrollment."""
from enrollment import Enrollment


def main():
    print("Создание новой заявки...")
    app = Enrollment("EDU-202610-0001", "student@example.com", "PY-100")
    print(f"Текущий статус: {app.status}")

    print("\nПеревод на проверку...")
    app.status = "on_review"

    print("Зачисление...")
    app.status = "enrolled"

    print("\nПопытка сделать недопустимый переход (из enrolled в new)...")
    try:
        app.status = "new"
    except ValueError as e:
        print(f"Ошибка (ожидаемо): {e}")

    print("\nИстория изменений:")
    for record in app.history():
        print(f"- {record['action']} -> {record['new_status']} ({record['timestamp'][:19]})")

    print("\nПопытка изменить историю снаружи (должна быть защищена):")
    hist = app.history()
    hist.clear()  # Очищаем копию
    print(f"Длина истории после очистки копии: {len(app.history())} (оригинал сохранен)")


if __name__ == '__main__':
    main()
