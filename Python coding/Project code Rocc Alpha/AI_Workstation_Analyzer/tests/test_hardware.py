import unittest

from hardware_detector import (
    HardwareDetector
)


class TestHardware(
    unittest.TestCase
):

    def test_scan(self):

        result = (
            HardwareDetector()
            .scan()
        )

        self.assertIn(
            "cpu",
            result
        )

        self.assertIn(
            "memory",
            result
        )


if __name__ == "__main__":
    unittest.main()
