"""Interactive calculator and unit converter."""
from __future__ import annotations
from decimal import Decimal, InvalidOperation, DivisionByZero
from typing import Callable

try:
    import requests
except ImportError:
    requests = None

DISTANCE_TO_METRES = {"km": Decimal("1000"), "m": Decimal("1"), "mi": Decimal("1609.344"), "ft": Decimal("0.3048")}
CURRENCY_CODES = ("USD", "INR", "EUR", "GBP", "JPY", "CAD", "AUD", "SGD")

def read_decimal(prompt: str) -> Decimal:
    while True:
        raw = input(prompt).strip()
        try:
            return Decimal(raw)
        except InvalidOperation:
            print("Please enter a valid number (for example, 12 or 3.5).")

def read_choice(prompt: str, choices: tuple[str, ...]) -> str:
    allowed = {c.lower() for c in choices}
    while True:
        value = input(prompt).strip().lower()
        if value in allowed:
            return value
        print("Choose one of: " + ", ".join(choices))

def calculate() -> None:
    print("\n  +  -  *  /  %")
    a, op, b = read_decimal("First number: "), read_choice("Operator (+, -, *, /, %): ", ("+", "-", "*", "/", "%")), read_decimal("Second number: ")
    if op in ("/", "%") and b == 0:
        print("Error: division by zero is not allowed.")
        return
    result = {"+": lambda: a+b, "-": lambda: a-b, "*": lambda: a*b, "/": lambda: a/b, "%": lambda: a%b}[op]()
    print(f"Result: {a} {op} {b} = {result.normalize()}")

def distance() -> None:
    print("Units:", ", ".join(DISTANCE_TO_METRES))
    source = read_choice("From unit: ", tuple(DISTANCE_TO_METRES))
    target = read_choice("To unit: ", tuple(DISTANCE_TO_METRES))
    value = read_decimal("Value: ")
    result = value * DISTANCE_TO_METRES[source] / DISTANCE_TO_METRES[target]
    print(f"{value} {source} = {result.quantize(Decimal('0.0001'))} {target}")

def temperature() -> None:
    source = read_choice("From (C/F/K): ", ("C", "F", "K")).upper()
    target = read_choice("To (C/F/K): ", ("C", "F", "K")).upper()
    value = read_decimal("Value: ")
    celsius = value if source == "C" else (value-32)*Decimal(5)/9 if source == "F" else value-Decimal("273.15")
    if source == "K" and value < 0:
        print("Kelvin cannot be below absolute zero.")
        return
    result = celsius if target == "C" else celsius*Decimal(9)/5+32 if target == "F" else celsius+Decimal("273.15")
    print(f"{value}°{source} = {result.quantize(Decimal('0.01'))}°{target}")

def get_live_rate(base: str, target: str) -> Decimal | None:
    if requests is None:
        return None
    try:
        response = requests.get(f"https://open.er-api.com/v6/latest/{base}", timeout=6)
        response.raise_for_status()
        data = response.json()
        if data.get("result") == "success" and target in data.get("rates", {}):
            return Decimal(str(data["rates"][target]))
    except (requests.RequestException, ValueError, KeyError):
        pass
    return None

def currency() -> None:
    print("Common codes:", ", ".join(CURRENCY_CODES))
    base = input("From currency (e.g. USD): ").strip().upper()
    target = input("To currency (e.g. INR): ").strip().upper()
    if len(base) != 3 or len(target) != 3 or not base.isalpha() or not target.isalpha():
        print("Use three-letter currency codes such as USD and INR.")
        return
    amount = read_decimal("Amount: ")
    rate = get_live_rate(base, target)
    if rate is not None:
        print(f"Live reference rate: 1 {base} = {rate} {target}")
    else:
        print("Live rate unavailable.")
        rate = read_decimal(f"Enter the rate (1 {base} = ? {target}): ")
    print(f"{amount} {base} = {(amount*rate).quantize(Decimal('0.01'))} {target}")

def main() -> None:
    actions: dict[str, Callable[[], None]] = {"1": calculate, "2": distance, "3": temperature, "4": currency}
    while True:
        print("\n" + "="*48 + "\n        PYTHON TOOLKIT | PROJECT 01\n" + "="*48)
        print("1. Calculator\n2. Distance converter\n3. Temperature converter\n4. Currency converter\n0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "0":
            print("Thanks for using Python Toolkit.")
            break
        action = actions.get(choice)
        if action:
            try:
                action()
            except (KeyboardInterrupt, EOFError):
                print("\nOperation cancelled.")
        else:
            print("Invalid option. Select 0–4.")

if __name__ == "__main__":
    main()
