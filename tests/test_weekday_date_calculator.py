import unittest
from datetime import date

from weekday_date_calculator import add_business_days, parse_date


class CalendarTests(unittest.TestCase):
    def test_iso_weekday(self):
        self.assertEqual(parse_date("2026-11-30").strftime("%A"), "Monday")

    def test_add_positive_business_days_skips_weekend(self):
        self.assertEqual(add_business_days(date(2026, 11, 27), 1), date(2026, 11, 30))

    def test_add_negative_business_days_skips_weekend(self):
        self.assertEqual(add_business_days(date(2026, 11, 30), -1), date(2026, 11, 27))

    def test_zero_keeps_date(self):
        day = date(2026, 11, 29)
        self.assertEqual(add_business_days(day, 0), day)

    def test_weekend_start_and_positive(self):
        self.assertEqual(add_business_days(date(2026, 11, 28), 1), date(2026, 11, 30))

    def test_weekend_start_and_negative(self):
        self.assertEqual(add_business_days(date(2026, 11, 29), -1), date(2026, 11, 27))

    def test_large_offset(self):
        self.assertEqual(add_business_days(date(2026, 1, 1), 5), date(2026, 1, 8))

    def test_leap_day(self):
        self.assertEqual(parse_date("2024-02-29").isoformat(), "2024-02-29")

    def test_invalid_calendar_date(self):
        with self.assertRaises(ValueError):
            parse_date("2025-02-29")

    def test_wrong_format(self):
        with self.assertRaises(ValueError):
            parse_date("11/30/2026")


if __name__ == "__main__":
    unittest.main()
