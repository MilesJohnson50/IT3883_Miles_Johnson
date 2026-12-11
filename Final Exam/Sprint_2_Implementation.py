"""IT 3883 Final Exam - Sprint 2: corrected coin statement converter."""

import re

# Store each spelling with its value and whether it is singular.
COINS = {
    "penny": (1, True), "pennies": (1, False),
    "nickel": (5, True), "nickels": (5, False),
    "dime": (10, True), "dimes": (10, False),
    "quarter": (25, True), "quarters": (25, False),
}


def split_groups(statement):
    """Recognize repeated 'and' or a comma list ending with 'and'."""
    statement = statement.strip().lower()
    if "," not in statement:
        return re.split(r"\s+and\s+", statement)

    # A comma list has at least three groups and one final conjunction.
    # Accept either an Oxford comma or no comma before the final 'and'.
    parts = re.split(r"\s*,\s*and\s+|\s+and\s+", statement)
    if len(parts) != 2 or "," in parts[1]:
        raise ValueError("Invalid list structure")
    earlier_groups = parts[0].split(",")
    if len(earlier_groups) < 2:
        raise ValueError("A comma list needs at least three groups")
    return earlier_groups + [parts[1]]


def convert_coins(statement):
    """Validate a statement and return its exact dollar amount."""
    total_cents = 0
    for group in split_groups(statement):
        # A full match rejects signs, decimals, extra words and punctuation.
        match = re.fullmatch(r"([0-9]+)\s+([a-z]+)", group.strip())
        if match is None:
            raise ValueError("Invalid quantity or group")
        quantity = int(match.group(1))
        denomination = match.group(2)
        if denomination not in COINS:
            raise ValueError("Unknown denomination")
        value, singular = COINS[denomination]

        # English agreement: exactly one coin is singular; all others plural.
        if singular != (quantity == 1):
            raise ValueError("Quantity and denomination do not agree")
        total_cents += quantity * value

    # Integer arithmetic ensures exact cents, including large totals.
    dollars, cents = divmod(total_cents, 100)
    return f"{dollars}.{cents:02d}"


def main():
    """Read one sentence and print the conversion or an error."""
    try:
        print(convert_coins(input()))
    except (ValueError, EOFError):
        print("Error: invalid coin statement.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
