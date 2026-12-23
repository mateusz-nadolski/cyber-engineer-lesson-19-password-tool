"""
Moduł zawiera klasę PasswordValidator, która służy do walidacji hasła na podstawie określonych kryteriów. 
Przykład użycia:
    validator = PasswordValidator(min_length=12, username="user123")
"""

class PasswordValidator:

    FORBIDDEN_PASSWORDS = {
        "password123",
        "admin123",
        "qwerty123"
    }

    def __init__(
        self,
        min_length=12,
        username="",
        require_lower=True,
        require_upper=True,
        require_digit=True,
        require_special=True
    ):
        if min_length < 1:
            raise ValueError("Długość musi wynosić co najmniej 1")

        self.min_length = min_length
        self.username = username
        self.require_lower = require_lower
        self.require_upper = require_upper
        self.require_digit = require_digit
        self.require_special = require_special

    def validate(self, password):
        problems = []

        has_lower = any(char.islower() for char in password)
        has_upper = any(char.isupper() for char in password)
        has_digit = any(char.isdigit() for char in password)
        has_special = any(
            not char.isalnum() and not char.isspace()
            for char in password
        )

        if self.require_lower and not has_lower:
            problems.append("brak małej litery")

        if self.require_upper and not has_upper:
            problems.append("brak wielkiej litery")

        if self.require_digit and not has_digit:
            problems.append("brak cyfry")

        if self.require_special and not has_special:
            problems.append("brak znaku specjalnego")

        if not password:
            problems.append("puste hasło")

        if password.lower() in self.FORBIDDEN_PASSWORDS:
            problems.append("hasło znajduje się na liście zakazanych")

        if self.username and self.username.lower() in password.lower():
            problems.append("hasło zawiera login użytkownika")

        if len(password) < self.min_length:
            problems.append(
                f"za krótkie (minimum {self.min_length})"
            )

        if password != password.strip():
            problems.append("spacja na początku lub końcu")

        return len(problems) == 0, problems

    def __str__(self):
        return (
            f"PasswordValidator("
            f"min_length={self.min_length}, "
            f"username_check={bool(self.username)}, "
            f"lower={self.require_lower}, "
            f"upper={self.require_upper}, "
            f"digit={self.require_digit}, "
            f"special={self.require_special})"
        )
