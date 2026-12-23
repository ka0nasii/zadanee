"""Модуль, содержащий класс Enrollment (Заявка) с историей изменений."""
from datetime import datetime
from typing import List, Dict, Any


class Enrollment:
    """Класс заявки на обучение с инкапсуляцией состояния и историей."""

    def __init__(self, enrollment_id: str, student_email: str, course_code: str, status: str = 'new'):
        self._enrollment_id = enrollment_id
        self._student_email = student_email
        self._course_code = course_code
        self._status = status
        self._history: List[Dict[str, Any]] = []
        # Записываем начальное состояние в историю
        self._add_to_history("Создание заявки", status)

    def _add_to_history(self, action: str, new_status: str) -> None:
        """Внутренний метод для добавления записи в историю."""
        self._history.append({
            "action": action,
            "new_status": new_status,
            "timestamp": datetime.now().isoformat()
        })

    @property
    def status(self) -> str:
        """Текущий статус заявки."""
        return self._status

    @status.setter
    def status(self, new_status: str) -> None:
        """
        Изменение статуса с проверкой допустимых переходов.
        Разрешено: new -> on_review -> enrolled / cancelled.
        """
        allowed_transitions = {
            'new': ['on_review', 'cancelled'],
            'on_review': ['enrolled', 'cancelled'],
            'enrolled': [],
            'cancelled': []
        }

        if new_status not in allowed_transitions.get(self._status, []):
            raise ValueError(f"Недопустимый переход статуса: из '{self._status}' в '{new_status}'")

        old_status = self._status
        self._status = new_status
        self._add_to_history(f"Смена статуса с '{old_status}'", new_status)

    def history(self) -> List[Dict[str, Any]]:
        """
        Возвращает КОПИЮ истории изменений.
        Возврат копии защищает внутреннее состояние от случайного изменения извне.
        """
        return self._history.copy()  # Копируем список, чтобы снаружи его нельзя было изменить

    def __repr__(self) -> str:
        return f"Enrollment(id={self._enrollment_id}, status={self._status})"
