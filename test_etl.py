"""Тесты для модуля etl_import.py (Этап 5)."""
import unittest
from etl_import import extract_and_validate


class TestEtl(unittest.TestCase):

    def setUp(self):
        students = {'belova@example.com', 'smirnova@example.com'}
        courses = {'PY-100'}
        self.valid, self.rejected = extract_and_validate(
            'data/final/enrollments_raw.csv', students, courses)

    def test_unknown_course_rejected(self):
        reasons = {r['enrollment_id']: r['rejection_reason'] for r in self.rejected}
        self.assertEqual(reasons['EDU-202610-0011'], 'Курс отсутствует в справочнике')

    def test_duplicate_rejected(self):
        self.assertEqual([r['enrollment_id'] for r in self.valid], ['EDU-202610-0006'])
        self.assertIn('Дубликат ID заявки', [r['rejection_reason'] for r in self.rejected])


if __name__ == '__main__':
    unittest.main()
