import unittest

from benchmark_engine import BenchmarkEngine


class TestRAM(unittest.TestCase):

    def test_ram(self):

        result = (
            BenchmarkEngine()
            .ram_test()
        )

        self.assertIn(
            "seconds",
            result
        )


if __name__ == "__main__":
    unittest.main()
