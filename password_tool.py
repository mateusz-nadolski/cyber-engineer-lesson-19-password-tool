import argparse
from password_validator import PasswordValidator


def main():
    parser = argparse.ArgumentParser(
        description="Narzędzie do walidacji hasła."
    )

    parser.add_argument(
        "--min-length",
        type=int,
        default=12,
        help="Minimalna długość hasła (domyślnie 12)"
    )

    parser.add_argument(
        "--username",
        type=str,
        default="",
        help="Nazwa użytkownika"
    )

    grp = parser.add_mutually_exclusive_group(required=True)

    grp.add_argument(
        "--password",
        type=str,
        help="Hasło do sprawdzenia"
    )

    grp.add_argument(
        "--file",
        type=str,
        help="Plik zawierający hasła do sprawdzenia"
    )

    args = parser.parse_args()

    try:
        validator = PasswordValidator(
            min_length=args.min_length,
            username=args.username
        )
    except ValueError as error:
        print(f"Błąd konfiguracji: {error}")
        return

    if args.password is not None:
        passwords = [args.password]

    elif args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as file:
                passwords = [line.rstrip("\n") for line in file]
        except FileNotFoundError:
            print(f"Błąd: nie znaleziono pliku: {args.file}")
            return

    for index, password in enumerate(passwords, start=1):
        is_valid, problems = validator.validate(password)

        print(f"\nTest {index}:")

        if not is_valid:
            print("Status: FAILED")
            for problem in problems:
                print(f"- {problem}")
        else:
            print("Status: OK")

if __name__ == "__main__":
    main()