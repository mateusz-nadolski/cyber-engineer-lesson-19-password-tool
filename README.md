# Password Tool

Proste narzędzie CLI do walidacji haseł napisane w Pythonie.

## Funkcjonalności

- Sprawdzanie długości i złożoności hasła.
- Wykrywanie pustych i zakazanych haseł.
- Sprawdzanie, czy hasło zawiera login użytkownika.
- Walidacja pojedynczego hasła lub haseł z pliku.
- Raportowanie wyników bez ujawniania haseł.

## Instalacja i uruchomienie

Wymagany Python 3.13+. Projekt nie wymaga zewnętrznych bibliotek.

Utwórz i aktywuj środowisko wirtualne:

    python3 -m venv .venv
    source .venv/bin/activate

Uruchom pomoc:

    python3 password_tool.py --help

Sprawdź pojedyncze hasło testowe:

    python3 password_tool.py --password 'CyberEngineer123!'

Sprawdź hasła z pliku:

    python3 password_tool.py --file data/passwords.txt

Zmień minimalną długość:

    python3 password_tool.py --min-length 8 --password 'CyberEngineer123!'

## Ograniczenia i bezpieczeństwo

- Narzędzie wykorzystuje prostą, lokalną listę zakazanych haseł.
- Nie sprawdza haseł w zewnętrznych bazach wycieków.
- Nie należy przekazywać prawdziwych haseł jako argumentów CLI, ponieważ mogą być widoczne w historii poleceń lub na liście procesów.
- Projekt wykorzystuje wyłącznie bibliotekę standardową Pythona.