import unittest

from benchmark_engine import BenchmarkEngine


class TestCPU(unittest.TestCase):

    def test_cpu(self):

        result = (
            BenchmarkEngine()
            .cpu_test()
        )

        self.assertIn(
            "seconds",
            result
        )


if __name__ == "__main__":
    unittest.main()
