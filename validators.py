"""Модуль валидации входных данных с использованием регулярных выражений."""
import re
from typing import Optional

# Регулярное выражение для проверки e-mail (строгое, с именованными группами)
EMAIL_PATTERN = re.compile(
    r"(?P<login>[a-zA-Z0-9_.+-]+)@(?P<domain>[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)"
)

# Регулярное выражение для проверки кода курса (например, PY-100, XX-999)
COURSE_PATTERN = re.compile(r"^[A-Z]{2}-\d{3}$")

# Регулярное выражение для проверки ID заявки (EDU-202609-0001, EDU-2026AA-0016)
# Год и месяц вынесены в именованные группы year и month
ENROLLMENT_ID_PATTERN = re.compile(r"^EDU-(?P<year>\d{4})(?P<month>\d{2})-\d{4}$")


def validate_email(email: str) -> bool:
    """Проверяет корректность e-mail через fullmatch."""
    if not email:
        return False
    return bool(EMAIL_PATTERN.fullmatch(email))


def validate_course_code(code: str) -> bool:
    """Проверяет, что код курса состоит из 2 букв, дефиса и 3 цифр."""
    if not code:
        return False
    return bool(COURSE_PATTERN.fullmatch(code))


def validate_enrollment_id(enrollment_id: str) -> bool:
    """
    Проверяет ID заявки.
    Использует именованные группы для извлечения года и месяца.
    """
    if not enrollment_id:
        return False
    return bool(ENROLLMENT_ID_PATTERN.fullmatch(enrollment_id))


def extract_email_domain(email: str) -> Optional[str]:
    """Извлекает домен из e-mail с помощью именованной группы."""
    match = EMAIL_PATTERN.fullmatch(email)
    if match:
        return match.group("domain")
    return None
