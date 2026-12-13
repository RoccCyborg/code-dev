from pathlib import Path

ROOT = Path("AI_Workstation_Analyzer")

dirs = [
    ROOT,
    ROOT / "tests",
    ROOT / "reports",
    ROOT / "logs",
    ROOT / "assets",
]

files = [
    "ai_workstation_analyzer.py",
    "gui.py",
    "hardware_detector.py",
    "framework_checker.py",
    "benchmark_engine.py",
    "workload_analyzer.py",
    "model_recommender.py",
    "model_database.py",
    "market_database.py",
    "report_generator.py",
    "auto_installer.py",
    "logger.py",
    "progress_manager.py",
    "requirements.txt",
    "install.bat",
    "run.bat",
    "build.bat",
    "clean.bat",
]

test_files = [
    "test_cpu.py",
    "test_ram.py",
    "test_disk.py",
    "test_gpu.py",
]

for d in dirs:
    d.mkdir(parents=True, exist_ok=True)

for file in files:
    p = ROOT / file
    p.touch(exist_ok=True)

for test in test_files:
    p = ROOT / "tests" / test
    p.touch(exist_ok=True)

print("Project structure created.")