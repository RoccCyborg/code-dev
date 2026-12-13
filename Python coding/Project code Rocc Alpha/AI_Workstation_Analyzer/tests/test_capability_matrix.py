import unittest

from workload_analyzer import (
    WorkloadAnalyzer
)


class TestCapabilities(
    unittest.TestCase
):

    def test_capability_generation(self):

        hardware = {

            "cpu": {
                "logical_cores": 16
            },

            "memory": {
                "total_gb": 32
            },

            "gpu": {
                "vram_gb": 12
            }
        }

        result = (
            WorkloadAnalyzer(
                hardware,
                {}
            )
            .analyze()
        )

        self.assertIn(
            "capabilities",
            result
        )


if __name__ == "__main__":
    unittest.main()
