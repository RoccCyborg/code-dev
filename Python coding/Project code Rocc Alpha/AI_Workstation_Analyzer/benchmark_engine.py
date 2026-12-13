import time
import os
import tempfile
import numpy as np


class BenchmarkEngine:

    def run_all(self):

        return {

            "cpu":
                self.cpu_test(),

            "ram":
                self.ram_test(),

            "disk":
                self.disk_test(),

            "gpu":
                self.gpu_test()
        }
    def run_mode(self, mode):

        if mode == "CPU Only":
            return {
                "cpu": self.cpu_test()
            }

        elif mode == "GPU Only":
            return {
                    "gpu": self.gpu_test()
            }

        elif mode == "CPU + GPU":
            return {
                "cpu": self.cpu_test(),
                "gpu": self.gpu_test()
            }

        elif mode == "LLM Capability":
            return {
                "cpu": self.cpu_test(),
                "gpu": self.gpu_test(),
                "type": "LLM Analysis"
            }

        elif mode == "Image Generation":
            return {
                "gpu": self.gpu_test(),
                "type": "Image Generation"
            }

        elif mode == "Speech Processing":
            return {
                "cpu": self.cpu_test(),
                "type": "Speech Processing"
            }

        elif mode == "Video Processing":
            return {
                "cpu": self.cpu_test(),
                "gpu": self.gpu_test(),
                "type": "Video Processing"
            }

        return self.run_all()

    def cpu_test(self):

        start = time.time()

        a = np.random.rand(
            2000,
            2000
        )

        b = np.random.rand(
            2000,
            2000
        )

        np.dot(a, b)

        elapsed = time.time() - start

        return {
            "seconds":
                round(elapsed, 2)
        }

    def ram_test(self):

        start = time.time()

        arr = np.random.rand(
            20000000
        )

        c = arr.copy()

        elapsed = time.time() - start

        return {
            "seconds":
                round(elapsed, 2)
        }

    def disk_test(self):

        file = tempfile.mktemp()

        data = os.urandom(
            50 * 1024 * 1024
        )

        start = time.time()

        with open(file, "wb") as f:
            f.write(data)

        write_time = (
            time.time() - start
        )

        os.remove(file)

        return {
            "write_seconds":
                round(
                    write_time,
                    2
                )
        }

    def gpu_test(self):

        try:

            import torch

            return {
                "cuda":
                    torch.cuda.is_available()
            }

        except Exception:

            return {
                "cuda": False
            }


if __name__ == "__main__":

    import json

    result = (
        BenchmarkEngine()
        .run_all()
    )

    print(
        json.dumps(
            result,
            indent=4
        )
    )
