import unittest

from benchmark_engine import BenchmarkEngine


class TestDisk(unittest.TestCase):

    def test_disk(self):

        result = (
            BenchmarkEngine()
            .disk_test()
        )

        self.assertIn(
            "write_seconds",
            result
        )


if __name__ == "__main__":
    unittest.main()
