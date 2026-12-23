"""Тесты чтения файлов с BOM и разными кодировками (Этап 7)."""
import unittest
from export_data import safe_parse_external_api
from unicode_diagnostics import read_names


class TestUnicode(unittest.TestCase):

    def test_utf8_bom_removed(self):
        names = read_names('data/final/names_utf8.txt', 'utf-8')
        self.assertFalse(names[0].startswith('\ufeff'))

    def test_cp1251_equals_utf8(self):
        cp1251_names = read_names('data/final/names_cp1251.txt', 'cp1251')
        utf8_names = read_names('data/final/names_utf8.txt', 'utf-8')
        self.assertEqual(cp1251_names, utf8_names)

    def test_html_response_is_rejected(self):
        self.assertIsNone(safe_parse_external_api('data/final/api_response_error.html'))


if __name__ == '__main__':
    unittest.main()
