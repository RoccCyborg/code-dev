import unittest

from benchmark_engine import BenchmarkEngine


class TestGPU(unittest.TestCase):

    def test_gpu(self):

        result = (
            BenchmarkEngine()
            .gpu_test()
        )

        self.assertIn(
            "cuda",
            result
        )


if __name__ == "__main__":
    unittest.main()
