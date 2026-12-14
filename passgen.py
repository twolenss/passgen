"""Generate cryptographically secure passwords from the command line."""

import argparse
import secrets
import string
import sys

CHARACTER_SETS = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "numbers": string.digits,
    "symbols": "!@#$%^&*()-_=+[]{};:,.?",
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="passgen",
        description="Generate a cryptographically secure password.",
        epilog="Example: passgen 20 --symbols",
    )
    parser.add_argument(
        "length",
        nargs="?",
        type=int,
        default=16,
        help="password length (default: 16; minimum: 8)",
    )
    parser.add_argument("--symbols", action="store_true", help="include symbols")
    parser.add_argument("--no-uppercase", action="store_true", help="exclude A-Z")
    parser.add_argument("--no-lowercase", action="store_true", help="exclude a-z")
    parser.add_argument("--no-numbers", action="store_true", help="exclude 0-9")
    return parser


def generate_password(length: int, selected_sets: list[str]) -> str:
    """Generate a password that includes at least one character from each set."""
    alphabet = "".join(selected_sets)
    characters = [secrets.choice(character_set) for character_set in selected_sets]
    characters.extend(secrets.choice(alphabet) for _ in range(length - len(characters)))
    secrets.SystemRandom().shuffle(characters)
    return "".join(characters)


def main() -> None:
    args = build_parser().parse_args()

    selected_sets = []
    if not args.no_uppercase:
        selected_sets.append(CHARACTER_SETS["uppercase"])
    if not args.no_lowercase:
        selected_sets.append(CHARACTER_SETS["lowercase"])
    if not args.no_numbers:
        selected_sets.append(CHARACTER_SETS["numbers"])
    if args.symbols:
        selected_sets.append(CHARACTER_SETS["symbols"])

    if args.length < 8:
        print("Error: passwords must be at least 8 characters long.", file=sys.stderr)
        sys.exit(2)
    if not selected_sets:
        print("Error: select at least one character type.", file=sys.stderr)
        sys.exit(2)
    if args.length < len(selected_sets):
        print(
            f"Error: length must be at least {len(selected_sets)} for your selected character types.",
            file=sys.stderr,
        )
        sys.exit(2)

    print(generate_password(args.length, selected_sets))


if __name__ == "__main__":
    main()
