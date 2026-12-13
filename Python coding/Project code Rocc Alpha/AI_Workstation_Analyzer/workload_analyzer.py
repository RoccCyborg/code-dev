"""
workload_analyzer.py

AI Capability Analysis Engine

Analyzes:
- CPU
- RAM
- GPU
- VRAM
- CUDA
- ROCm

Calculates:
- Compatibility scores
- Capability matrix
- Quantized model support
- Fine-tuning readiness
"""


class WorkloadAnalyzer:

    def __init__(
        self,
        hardware,
        frameworks
    ):

        self.hardware = hardware
        self.frameworks = frameworks

    # ==================================================
    # MAIN ANALYSIS
    # ==================================================

    def analyze(self):

        cpu = self.hardware.get(
            "cpu",
            {}
        )

        memory = self.hardware.get(
            "memory",
            {}
        )

        gpu = self.hardware.get(
            "gpu",
            {}
        )

        ram = memory.get(
            "total_gb",
            0
        )

        threads = cpu.get(
            "logical_cores",
            0
        )

        vram = gpu.get(
            "vram_gb",
            0
        )

        cuda = gpu.get(
            "cuda",
            False
        )

        overall_score = self.calculate_score(
            ram,
            vram,
            threads
        )

        capabilities = self.generate_capabilities(
            ram,
            vram,
            threads,
            cuda
        )

        quantization = self.quantized_support(
            ram,
            vram
        )

        return {

            "overall_score":
                overall_score,

            "hardware_tier":
                self.hardware_tier(
                    ram,
                    vram
                ),

            "scores": {

                "llm":
                    self.llm_score(
                        ram,
                        vram
                    ),

                "image_ai":
                    self.image_score(
                        vram
                    ),

                "speech_ai":
                    self.speech_score(
                        threads
                    ),

                "video_ai":
                    self.video_score(
                        vram
                    ),

                "fine_tuning":
                    self.finetune_score(
                        vram
                    )
            },

            "capabilities":
                capabilities,

            "quantization":
                quantization
        }

    # ==================================================
    # SCORING
    # ==================================================

    def calculate_score(
        self,
        ram,
        vram,
        threads
    ):

        score = (
            ram +
            (vram * 2) +
            (threads * 2)
        )

        return min(
            100,
            int(score)
        )

    def llm_score(
        self,
        ram,
        vram
    ):

        return min(
            100,
            int(ram + (vram * 3))
        )

    def image_score(
        self,
        vram
    ):

        return min(
            100,
            int(vram * 4)
        )

    def speech_score(
        self,
        threads
    ):

        return min(
            100,
            int(threads * 5)
        )

    def video_score(
        self,
        vram
    ):

        return min(
            100,
            int(vram * 3)
        )

    def finetune_score(
        self,
        vram
    ):

        return min(
            100,
            int(vram * 4)
        )

    # ==================================================
    # HARDWARE TIER
    # ==================================================

    def hardware_tier(
        self,
        ram,
        vram
    ):

        if ram >= 128 and vram >= 48:
            return "Workstation AI"

        elif ram >= 64 and vram >= 24:
            return "High-End AI"

        elif ram >= 32 and vram >= 12:
            return "Prosumer AI"

        elif ram >= 16 and vram >= 8:
            return "Entry AI"

        return "Basic"

    # ==================================================
    # CAPABILITY MATRIX
    # ==================================================

    def generate_capabilities(
        self,
        ram,
        vram,
        threads,
        cuda
    ):

        return {

            "llama_8b":
                ram >= 16,

            "phi_4":
                ram >= 16,

            "gemma":
                ram >= 16,

            "qwen_14b":
                ram >= 32,

            "deepseek_coder":
                ram >= 32,

            "llama_70b":
                (
                    ram >= 128 and
                    vram >= 48
                ),

            "whisper_large":
                threads >= 8,

            "xtts":
                threads >= 8,

            "sdxl":
                vram >= 8,

            "flux":
                vram >= 16,

            "cogvideox":
                vram >= 24,

            "rag":
                ram >= 16,

            "lora":
                vram >= 8,

            "qlora":
                vram >= 12,

            "full_finetuning":
                vram >= 48,

            "cuda_available":
                cuda
        }

    # ==================================================
    # QUANTIZATION ESTIMATES
    # ==================================================

    def quantized_support(
        self,
        ram,
        vram
    ):

        return {

            "7B_Q4":
                vram >= 6,

            "8B_Q4":
                vram >= 8,

            "14B_Q4":
                vram >= 12,

            "32B_Q4":
                vram >= 24,

            "70B_Q4":
                vram >= 48,

            "70B_FP16":
                vram >= 140
        }


if __name__ == "__main__":

    sample_hardware = {

        "cpu": {
            "logical_cores": 16
        },

        "memory": {
            "total_gb": 32
        },

        "gpu": {
            "cuda": True,
            "vram_gb": 12
        }
    }

    analyzer = WorkloadAnalyzer(
        sample_hardware,
        {}
    )

    import json

    print(
        json.dumps(
            analyzer.analyze(),
            indent=4
        )
    )
