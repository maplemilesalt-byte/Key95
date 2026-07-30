import random
import unittest
from datetime import date

from key95 import generate_code, validate_code


class Key95Tests(unittest.TestCase):
    def test_generated_codes_are_valid(self):
        rng = random.Random(95)
        for _ in range(1000):
            self.assertTrue(validate_code(generate_code(rng=rng)))

    def test_can_generate_known_date_prefixes(self):
        rng = random.Random(1)
        self.assertTrue(generate_code(rng=rng, selected_date=date(1995, 1, 1)).startswith("00195-OEM-"))
        self.assertTrue(generate_code(rng=rng, selected_date=date(2003, 12, 31)).startswith("36503-OEM-"))

    def test_rejects_invalid_oem_checksum(self):
        self.assertFalse(validate_code("00195-OEM-0011111-12345"))

    def test_rejects_date_outside_range(self):
        self.assertFalse(validate_code("00194-OEM-0000000-12345"))
        self.assertFalse(validate_code("00104-OEM-0000000-12345"))


if __name__ == "__main__":
    unittest.main()
