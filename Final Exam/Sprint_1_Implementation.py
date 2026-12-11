"""IT 3883 Final Exam - Sprint 1: coin statement converter."""

# Each denomination is mapped to its value in cents.
COIN_VALUES = {
    "penny": 1, "pennies": 1,
    "nickel": 5, "nickels": 5,
    "dime": 10, "dimes": 10,
    "quarter": 25, "quarters": 25,
}


def convert_coins(statement):
    """Convert an 'and'-separated coin statement to a dollar string."""
    total_cents = 0

    # The first design uses the separator shown in the supplied examples.
    for group in statement.strip().lower().split(" and "):
        quantity_text, denomination = group.split()
        quantity = int(quantity_text)
        total_cents += quantity * COIN_VALUES[denomination]

    # Keep money in integer cents to avoid floating-point rounding errors.
    dollars, cents = divmod(total_cents, 100)
    return f"{dollars}.{cents:02d}"


def main():
    """Read one sentence and print the conversion or an error."""
    try:
        print(convert_coins(input()))
    except (ValueError, KeyError, EOFError):
        print("Error: invalid coin statement.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
