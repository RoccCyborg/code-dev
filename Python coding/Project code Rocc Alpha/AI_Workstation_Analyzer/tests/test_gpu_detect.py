import unittest

from hardware_detector import (
    HardwareDetector
)


class TestGPUDetect(
    unittest.TestCase
):

    def test_gpu_exists(self):

        data = (
            HardwareDetector()
            .scan()
        )

        self.assertIn(
            "gpu",
            data
        )

    def test_gpu_fields(self):

        gpu = (
            HardwareDetector()
            .scan()["gpu"]
        )

        self.assertIn(
            "gpu_name",
            gpu
        )

        self.assertIn(
            "vendor",
            gpu
        )

        self.assertIn(
            "cuda",
            gpu
        )


if __name__ == "__main__":
    unittest.main()
