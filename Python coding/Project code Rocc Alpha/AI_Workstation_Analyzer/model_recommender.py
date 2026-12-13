from model_database import MODELS


class ModelRecommender:

    def __init__(
        self,
        hardware,
        workloads
    ):

        self.hardware = hardware
        self.workloads = workloads

    def recommend(self):

        ram = self.hardware[
            "memory"
        ]["total_gb"]

        gpu = self.hardware.get(
            "gpu",
            {}
        )

        vram = gpu.get(
            "vram_gb",
            0
        )

        supported = []

        unsupported = []

        for model,data in MODELS.items():

            if (
                ram >= data["min_ram"]
                and
                vram >= data["min_vram"]
            ):

                supported.append({

                    "name": model,

                    "estimated_memory":
                        data[
                            "estimated_memory"
                        ]
                })

            else:

                unsupported.append(
                    model
                )

        return {

            "supported":

                supported,

            "unsupported":

                unsupported
        }
