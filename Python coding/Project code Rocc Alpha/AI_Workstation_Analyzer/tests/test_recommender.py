import unittest

from model_recommender import (
    ModelRecommender
)


class TestRecommender(
    unittest.TestCase
):

    def test_models(self):

        hardware = {

            "memory": {
                "total_gb": 64
            },

            "gpu": {
                "vram_gb": 24
            }
        }

        workloads = {}

        result = (
            ModelRecommender(
                hardware,
                workloads
            )
            .recommend()
        )

        self.assertIn(
            "supported",
            result
        )

        self.assertGreater(
            len(result["supported"]),
            0
        )

    def test_structure(self):

        hardware = {

            "memory": {
                "total_gb": 32
            },

            "gpu": {
                "vram_gb": 12
            }
        }

        result = (
            ModelRecommender(
                hardware,
                {}
            )
            .recommend()
        )

        self.assertIn(
            "supported",
            result
        )

        self.assertIn(
            "unsupported",
            result
        )


if __name__ == "__main__":
    unittest.main()
