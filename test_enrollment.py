"""Тесты для класса Enrollment (Этап 6)."""
import unittest
from enrollment import Enrollment


class TestEnrollment(unittest.TestCase):

    def setUp(self):
        """Вызывается перед каждым тестом. Создает чистую заявку."""
        self.app = Enrollment("EDU-202610-0001", "test@example.com", "PY-100")

    def test_initial_status(self):
        self.assertEqual(self.app.status, 'new')

    def test_valid_transition(self):
        self.app.status = 'on_review'
        self.assertEqual(self.app.status, 'on_review')
        self.app.status = 'enrolled'
        self.assertEqual(self.app.status, 'enrolled')

    def test_invalid_transition(self):
        # Из 'new' нельзя сразу в 'enrolled' (только через on_review)
        with self.assertRaises(ValueError):
            self.app.status = 'enrolled'

    def test_history_isolation(self):
        # Проверяем, что возвращается копия, а не оригинал
        history_copy = self.app.history()
        history_copy.clear()
        self.assertEqual(len(self.app.history()), 1)  # В истории только "Создание заявки"

    def test_history_records_actions(self):
        self.app.status = 'on_review'
        self.app.status = 'cancelled'
        history = self.app.history()
        self.assertEqual(len(history), 3)
        self.assertEqual(history[1]['new_status'], 'on_review')
        self.assertEqual(history[2]['new_status'], 'cancelled')


if __name__ == '__main__':
    unittest.main()
