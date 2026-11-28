# Weekday Date Calculator

An offline date utility that reports the weekday and moves forward or backward by Monday-Friday business days.

## Requirements

- Python 3.11 or later
- No dependencies or network access

## Usage

```powershell
py weekday_date_calculator.py 2026-11-27
py weekday_date_calculator.py 2026-11-27 --business-days 1
py weekday_date_calculator.py 2026-11-30 --business-days -1
```

Without `--business-days`, the provided date is reported. Offsets exclude the starting date and skip Saturday and Sunday. Public holidays are not excluded. Output is JSON; malformed dates or date overflow return exit code `2`.

## Tests

```powershell
py -3.12 -m unittest discover -s tests -v
py -3.11 -m unittest discover -s tests -v
```

## License

MIT. See [LICENSE](LICENSE).
