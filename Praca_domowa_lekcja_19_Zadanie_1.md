# Praca domowa — Lekcja 19, Zadanie 1: Password Tool

## Cel zadania

Przygotowanie narzędzia CLI w Pythonie do sprawdzania siły haseł. Projekt wykorzystuje klasę `PasswordValidator`, a uruchamianie i obsługę argumentów realizuje moduł `password_tool.py`.

## Struktura projektu

```text
password-tool/
├── data/
│   └── passwords.txt
├── password_tool.py
├── password_validator.py
├── requirements.txt
├── README.md
└── .gitignore
```

Środowisko wirtualne `.venv/` oraz katalogi `__pycache__/` są wykluczone z repozytorium przez `.gitignore`.

## Implementacja

### `password_validator.py`

Moduł zawiera klasę `PasswordValidator`, która:

- przyjmuje konfigurację walidacji w konstruktorze `__init__`,
- sprawdza minimalną długość hasła,
- sprawdza obecność małych i wielkich liter, cyfr oraz znaków specjalnych,
- wykrywa puste hasło,
- sprawdza hasła znajdujące się na liście zakazanych,
- może sprawdzić, czy hasło zawiera login użytkownika,
- wykrywa spacje na początku lub końcu hasła,
- zwraca status walidacji (`True` lub `False`) oraz listę problemów,
- udostępnia bezpieczny opis konfiguracji przez `__str__`, bez wypisywania hasła ani loginu.

Minimalna długość hasła nie może być mniejsza niż 1 — w przeciwnym razie konstruktor zgłasza `ValueError`.

### `password_tool.py`

Moduł stanowi punkt wejścia programu i wykorzystuje `argparse`.

Obsługiwane argumenty:

- `--password` — sprawdzenie pojedynczego hasła,
- `--file` — sprawdzenie haseł z pliku,
- `--min-length` — ustawienie minimalnej długości hasła,
- `--username` — przekazanie loginu do sprawdzenia,
- `--help` — wyświetlenie pomocy.

Argumenty `--password` i `--file` należą do grupy wzajemnie wykluczającej się — należy podać dokładnie jeden z nich.

Program obsługuje błędną konfigurację oraz brak wskazanego pliku. Raport pokazuje numer testu, status i listę problemów, ale nie wypisuje sprawdzanych haseł.

Kod uruchamia funkcję `main()` tylko wtedy, gdy plik jest wykonywany bezpośrednio. Dzięki temu moduł `password_validator` można importować bez uruchamiania interfejsu CLI.

## Zależności

Projekt korzysta wyłącznie z biblioteki standardowej Pythona. Nie wymaga instalowania zewnętrznych pakietów.

Informacja ta znajduje się w `requirements.txt`.

## Wykonane testy

Sprawdzono między innymi:

- wyświetlenie pomocy przez `--help`,
- poprawne hasło przekazane przez `--password`,
- niepoprawne i zbyt krótkie hasło,
- zmianę minimalnej długości przez `--min-length`,
- odrzucenie minimalnej długości mniejszej niż 1,
- wzajemne wykluczanie argumentów `--password` i `--file`,
- obsługę nieistniejącego pliku,
- obsługę pustego hasła,
- import klasy `PasswordValidator` bez uruchamiania CLI,
- przetwarzanie pliku testowego zawierającego różne przypadki, w tym pusty wiersz,
- wykrywanie spacji na początku lub końcu hasła.

## Dokumentacja

Plik `README.md` w katalogu projektu zawiera opis narzędzia, instrukcję instalacji i uruchamiania, przykłady użycia oraz ograniczenia i uwagi dotyczące bezpieczeństwa.

## Repozytorium GitHub

Projekt został umieszczony w repozytorium:

[cyber-engineer-lesson-19-password-tool](https://github.com/mateusz-nadolski/cyber-engineer-lesson-19-password-tool)

Repozytorium zostało wypchnięte na GitHub. Zgodnie z checklistą nauczyciela powinno być prywatne; aktualnie zostało ustawione jako publiczne, aby udostępnić je nauczycielowi. W razie potrzeby należy zmienić widoczność repozytorium na prywatną i udostępnić nauczycielowi dostęp.

## Uwagi bezpieczeństwa

- Nie należy przekazywać prawdziwych haseł jako argumentów `--password`, ponieważ argumenty procesu mogą być widoczne w historii powłoki lub na liście procesów.
- Do testów należy używać wyłącznie fikcyjnych haseł.
- Przed dalszym udostępnianiem repozytorium należy sprawdzić nie tylko bieżące pliki, ale również historię commitów pod kątem prawdziwych haseł lub innych danych poufnych.
- Samo usunięcie wrażliwej wartości w nowym commicie nie usuwa jej z wcześniejszych commitów.

## Status

Zadanie 1 zostało zaimplementowane, przetestowane i opublikowane w repozytorium GitHub. Do ostatecznego potwierdzenia zgodności z checklistą pozostaje upewnienie się, że repozytorium nie zawiera prawdziwych haseł w plikach ani w historii Git oraz rozstrzygnięcie kwestii jego prywatności.
