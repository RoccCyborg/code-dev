"""
framework_checker.py
"""

from importlib.util import find_spec
import subprocess


class FrameworkChecker:

    def scan(self):

        return {
            "torch": self.check_module("torch"),
            "tensorflow": self.check_module("tensorflow"),
            "transformers": self.check_module("transformers"),
            "onnxruntime": self.check_module("onnxruntime"),
            "ollama": self.check_command("ollama"),
            "docker": self.check_command("docker")
        }

    def check_module(self, name):

        return {
            "installed":
                find_spec(name) is not None
        }

    def check_command(self, cmd):

        try:

            result = subprocess.run(
                [cmd, "--version"],
                capture_output=True,
                text=True
            )

            return {
                "installed":
                    result.returncode == 0
            }

        except Exception:

            return {
                "installed": False
            }


if __name__ == "__main__":

    import json

    print(
        json.dumps(
            FrameworkChecker().scan(),
            indent=4
        )
    )
