# Project 01 — Interactive Calculator & Unit Converter

A polished beginner-friendly command-line utility built with Python's standard library.

## Features
- Addition, subtraction, multiplication, division, and modulo.
- Safe input validation and division-by-zero handling.
- Distance conversion: kilometres, miles, metres, and feet.
- Temperature conversion: Celsius, Fahrenheit, and Kelvin.
- Currency conversion using a live, key-free exchange-rate endpoint, with a manual-rate fallback.
- Repeating menu, readable output, and a small test suite.

## Requirements
- Python 3.10 or newer.
- Internet is optional. Live currency rates use `requests`; if it is unavailable or the service cannot be reached, the app asks you to enter a rate manually.

## Run
```bash
python -m pip install -r requirements.txt
python main.py
```
On Windows, use `py main.py` if `python` is not recognized.

## Tests
```bash
python -m unittest discover -s tests -v
```

## Currency note
The app retrieves rates from `https://open.er-api.com/v6/latest/{BASE}`. If live rates are unavailable, enter the exchange rate supplied by a trusted source. This is a learning project, not a financial service.
