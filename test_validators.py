"""Тесты для модуля validators.py (Этап 3)."""
import unittest
from validators import (
    extract_email_domain,
    validate_course_code,
    validate_email,
    validate_enrollment_id,
)


class TestValidators(unittest.TestCase):

    def test_email_valid(self):
        self.assertTrue(validate_email("ivanov@example.com"))
        self.assertTrue(validate_email("test.user+tag@domain.co.uk"))

    def test_email_invalid(self):
        self.assertFalse(validate_email("invalid-email"))
        self.assertFalse(validate_email("user@"))
        self.assertFalse(validate_email("@domain.com"))

    def test_course_code_valid(self):
        self.assertTrue(validate_course_code("PY-100"))
        self.assertTrue(validate_course_code("XX-999"))

    def test_course_code_invalid(self):
        self.assertFalse(validate_course_code("PY-10"))
        self.assertFalse(validate_course_code("PY100"))
        self.assertFalse(validate_course_code("python-100"))

    def test_enrollment_id_valid(self):
        self.assertTrue(validate_enrollment_id("EDU-202610-0001"))
        self.assertTrue(validate_enrollment_id("EDU-202512-9999"))

    def test_enrollment_id_invalid(self):
        self.assertFalse(validate_enrollment_id("EDU-2026AA-0016"))  # Буквы вместо месяца
        self.assertFalse(validate_enrollment_id("EDU-2026-0001"))    # Нет месяца
        self.assertFalse(validate_enrollment_id("ABC-202610-0001"))  # Неверный префикс

    def test_extract_email_domain(self):
        self.assertEqual(extract_email_domain("user@example.com"), "example.com")
        self.assertIsNone(extract_email_domain("invalid-email"))


if __name__ == '__main__':
    unittest.main()
