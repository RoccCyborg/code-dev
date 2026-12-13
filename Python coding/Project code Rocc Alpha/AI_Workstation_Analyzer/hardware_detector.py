"""
hardware_detector.py

AI Workstation Analyzer Hardware Detection

Detects:
- OS
- CPU
- RAM
- Swap
- GPU (NVIDIA / AMD / Intel)
- CUDA
- ROCm
- Storage
"""

import platform
import psutil
import subprocess

try:
    import cpuinfo
except ImportError:
    cpuinfo = None


class HardwareDetector:

    def __init__(self):
        pass

    # ==================================================
    # MAIN SCAN
    # ==================================================

    def scan(self):

        return {

            "system":
                self.system_info(),

            "cpu":
                self.cpu_info(),

            "memory":
                self.memory_info(),

            "gpu":
                self.gpu_info(),

            "storage":
                self.storage_info()
        }

    # ==================================================
    # SYSTEM
    # ==================================================

    def system_info(self):

        return {

            "os":
                platform.platform(),

            "machine":
                platform.machine(),

            "processor":
                platform.processor(),

            "hostname":
                platform.node()
        }

    # ==================================================
    # CPU
    # ==================================================

    def cpu_info(self):

        cpu_name = "Unknown"

        try:

            if cpuinfo:

                info = cpuinfo.get_cpu_info()

                cpu_name = info.get(
                    "brand_raw",
                    "Unknown"
                )

        except Exception:
            pass

        freq = psutil.cpu_freq()

        return {

            "brand":
                cpu_name,

            "physical_cores":
                psutil.cpu_count(
                    logical=False
                ),

            "logical_cores":
                psutil.cpu_count(
                    logical=True
                ),

            "frequency_mhz":
                round(freq.max, 2)
                if freq else 0,

            "current_frequency_mhz":
                round(freq.current, 2)
                if freq else 0
        }

    # ==================================================
    # MEMORY
    # ==================================================

    def memory_info(self):

        mem = psutil.virtual_memory()

        swap = psutil.swap_memory()

        return {

            "total_gb":
                round(
                    mem.total /
                    (1024 ** 3),
                    2
                ),

            "available_gb":
                round(
                    mem.available /
                    (1024 ** 3),
                    2
                ),

            "used_gb":
                round(
                    (
                        mem.total -
                        mem.available
                    ) /
                    (1024 ** 3),
                    2
                ),

            "used_percent":
                mem.percent,

            "swap_gb":
                round(
                    swap.total /
                    (1024 ** 3),
                    2
                )
        }

    # ==================================================
    # GPU
    # ==================================================

    def gpu_info(self):

        gpu = {

            "gpu_name":
                "Unknown",

            "vendor":
                "Unknown",

            "gpu_count":
                0,

            "vram_gb":
                0,

            "cuda":
                False,

            "rocm":
                False,

            "acceleration": []
        }

        # ----------------------------------
        # NVIDIA-SMI Detection
        # ----------------------------------

        try:

            result = subprocess.run(

                [
                    "nvidia-smi",
                    "--query-gpu=name,memory.total",
                    "--format=csv,noheader"
                ],

                capture_output=True,
                text=True,
                timeout=5

            )

            if result.returncode == 0:

                first_gpu = (
                    result.stdout
                    .splitlines()[0]
                )

                name, memory = (
                    first_gpu
                    .split(",")
                )

                gpu["vendor"] = (
                    "NVIDIA"
                )

                gpu["gpu_name"] = (
                    name.strip()
                )

                gpu["vram_gb"] = round(
                    float(
                        memory.replace(
                            "MiB",
                            ""
                        ).strip()
                    ) / 1024,
                    1
                )

                gpu["cuda"] = True

                gpu["acceleration"].append(
                    "CUDA"
                )

        except Exception:
            pass

        # ----------------------------------
        # PyTorch CUDA Check
        # ----------------------------------

        try:

            import torch

            if torch.cuda.is_available():

                gpu["cuda"] = True

                gpu["gpu_count"] = (
                    torch.cuda.device_count()
                )

                if (
                    gpu["gpu_name"]
                    == "Unknown"
                ):

                    gpu["gpu_name"] = (
                        torch.cuda.get_device_name(
                            0
                        )
                    )

                    gpu["vendor"] = (
                        "NVIDIA"
                    )

        except Exception:
            pass

        # ----------------------------------
        # Windows WMI Detection
        # ----------------------------------

        try:

            import wmi

            c = wmi.WMI()

            adapters = (
                c.Win32_VideoController()
            )

            if adapters:

                adapter_name = (
                    adapters[0].Name
                )

                if (
                    gpu["gpu_name"]
                    == "Unknown"
                ):

                    gpu["gpu_name"] = (
                        adapter_name
                    )

                lower = (
                    adapter_name.lower()
                )

                if "nvidia" in lower:

                    gpu["vendor"] = (
                        "NVIDIA"
                    )

                elif (
                    "radeon" in lower
                    or
                    "amd" in lower
                ):

                    gpu["vendor"] = (
                        "AMD"
                    )

                    gpu["rocm"] = True

                    gpu[
                        "acceleration"
                    ].append(
                        "ROCm"
                    )

                elif "intel" in lower:

                    gpu["vendor"] = (
                        "Intel"
                    )

                    gpu[
                        "acceleration"
                    ].append(
                        "OneAPI"
                    )

        except Exception:
            pass

        return gpu

    # ==================================================
    # STORAGE
    # ==================================================

    def storage_info(self):

        drives = []

        for partition in psutil.disk_partitions():

            try:

                usage = psutil.disk_usage(
                    partition.mountpoint
                )

                drives.append({

                    "device":
                        partition.device,

                    "mount":
                        partition.mountpoint,

                    "filesystem":
                        partition.fstype,

                    "total_gb":
                        round(
                            usage.total /
                            (1024 ** 3),
                            2
                        ),

                    "free_gb":
                        round(
                            usage.free /
                            (1024 ** 3),
                            2
                        ),

                    "used_percent":
                        usage.percent
                })

            except Exception:
                pass

        return drives


# ==================================================
# TEST
# ==================================================

if __name__ == "__main__":

    import json

    detector = HardwareDetector()

    result = detector.scan()

    print(
        json.dumps(
            result,
            indent=4
        )
    )
