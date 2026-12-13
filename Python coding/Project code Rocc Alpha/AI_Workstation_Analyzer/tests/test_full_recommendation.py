import unittest

from workload_analyzer import (
    WorkloadAnalyzer
)

from model_recommender import (
    ModelRecommender
)


class TestFullRecommendation(
    unittest.TestCase
):

    def test_pipeline(self):

        hardware = {

            "cpu": {
                "logical_cores": 16
            },

            "memory": {
                "total_gb": 32
            },

            "gpu": {
                "vram_gb": 12,
                "cuda": True
            }
        }

        workloads = (
            WorkloadAnalyzer(
                hardware,
                {}
            )
            .analyze()
        )

        recommendations = (
            ModelRecommender(
                hardware,
                workloads
            )
            .recommend()
        )

        self.assertTrue(
            len(
                recommendations[
                    "supported"
                ]
            ) > 0
        )


if __name__ == "__main__":
    unittest.main()
