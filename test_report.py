"""Тесты для модуля fixed_report.py."""
import unittest
from fixed_report import average_duration, top_courses, find_by_status, report_line


class TestFixedReport(unittest.TestCase):
    def test_average_duration_with_none(self):
        rows = [("1", "new", 10.0), ("2", "new", None), ("3", "new", 20.0)]
        self.assertEqual(average_duration(rows), 15.0)

    def test_average_duration_empty(self):
        self.assertEqual(average_duration([]), 0.0)

    def test_top_courses_order(self):
        rows = [("PY", 1), ("DA", 2), ("PY", 3), ("QA", 4), ("PY", 5), ("DA", 6)]
        self.assertEqual(top_courses(rows, limit=2), [("PY", 3), ("DA", 2)])

    def test_find_by_status_no_mutation(self):
        original = [("1", "b"), ("2", "a"), ("3", "b")]
        original_copy = original.copy()
        res = find_by_status(original, "b")
        self.assertEqual(original, original_copy)  # Проверка, что исходный список не изменен
        self.assertEqual(len(res), 2)

    def test_report_line_none(self):
        self.assertEqual(report_line(None, None), "Заявка UNKNOWN в статусе unknown")


if __name__ == '__main__':
    unittest.main()
