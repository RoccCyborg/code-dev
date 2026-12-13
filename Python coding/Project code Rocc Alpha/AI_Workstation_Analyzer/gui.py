import threading
import queue
import json
import customtkinter as ctk
from tkinter import messagebox

from hardware_detector import HardwareDetector
from framework_checker import FrameworkChecker
from benchmark_engine import BenchmarkEngine
from workload_analyzer import WorkloadAnalyzer
from model_recommender import ModelRecommender
from report_generator import ReportGenerator

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class AnalyzerGUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("AI Workstation Analyzer")
        self.geometry("1400x900")

        self.results = None

        self.update_queue = queue.Queue()

        self.create_ui()

        self.after(
            100,
            self.process_updates
        )

    def create_ui(self):

        top = ctk.CTkFrame(self)
        top.pack(fill="x", padx=10, pady=10)

        self.analysis_mode = ctk.CTkOptionMenu(
            top,
            values=[
                "Full System Analysis",
                "CPU Only",
                "GPU Only",
                "CPU + GPU",
                "LLM Capability",
                "Fine Tuning",
                "Image Generation",
                "Speech Processing",
                "Video Processing",
                "RAG Workloads",
                "Market Comparison"
            ]
        )

        self.analysis_mode.pack(
            side="left",
            padx=10
        )

        self.analyze_btn = ctk.CTkButton(
            top,
            text="Analyze",
            command=self.start_analysis
        )

        self.analyze_btn.pack(
            side="left",
            padx=10
        )

        self.export_btn = ctk.CTkButton(
            top,
            text="Export Reports",
            command=self.export_reports
        )

        self.export_btn.pack(
            side="left",
            padx=10
        )

        self.progress = ctk.CTkProgressBar(self)
        self.progress.pack(
            fill="x",
            padx=20
        )

        self.progress.set(0)

        self.tabs = ctk.CTkTabview(self)

        self.tabs.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        for tab in [
            "Dashboard",
            "Hardware",
            "Frameworks",
            "Benchmarks",
            "Capabilities",
            "Recommendations",
            "Logs"
        ]:
            self.tabs.add(tab)

        self.dashboard_text = ctk.CTkTextbox(
            self.tabs.tab("Dashboard")
        )
        self.dashboard_text.pack(
            fill="both",
            expand=True
        )

        self.hardware_text = ctk.CTkTextbox(
            self.tabs.tab("Hardware")
        )
        self.hardware_text.pack(
            fill="both",
            expand=True
        )

        self.framework_text = ctk.CTkTextbox(
            self.tabs.tab("Frameworks")
        )
        self.framework_text.pack(
            fill="both",
            expand=True
        )

        self.benchmark_text = ctk.CTkTextbox(
            self.tabs.tab("Benchmarks")
        )
        self.benchmark_text.pack(
            fill="both",
            expand=True
        )

        self.capability_text = ctk.CTkTextbox(
            self.tabs.tab("Capabilities")
        )
        self.capability_text.pack(
            fill="both",
            expand=True
        )

        self.recommendation_text = ctk.CTkTextbox(
            self.tabs.tab("Recommendations")
        )
        self.recommendation_text.pack(
            fill="both",
            expand=True
        )

        self.log_text = ctk.CTkTextbox(
            self.tabs.tab("Logs")
        )
        self.log_text.pack(
            fill="both",
            expand=True
        )

    def start_analysis(self):

        self.analyze_btn.configure(
            state="disabled"
        )

        thread = threading.Thread(
            target=self.run_analysis,
            daemon=True
        )

        thread.start()

    def run_analysis(self):

        try:

            self.update_queue.put(
                (0.1, "Hardware scan")
            )

            hardware = (
                HardwareDetector()
                .scan()
            )

            self.update_queue.put(
                (0.25, "Framework scan")
            )

            frameworks = (
                FrameworkChecker()
                .scan()
            )

            self.update_queue.put(
                (0.50, "Running benchmarks")
            )

            mode = self.analysis_mode.get()

            benchmarks = (
                BenchmarkEngine()
                .run_mode(mode)
            )


            self.update_queue.put(
                (0.75, "Analyzing workloads")
            )

            workloads = (
                WorkloadAnalyzer(
                    hardware,
                    frameworks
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

            self.results = {

                "hardware": hardware,
                "frameworks": frameworks,
                "benchmarks": benchmarks,
                "workloads": workloads,
                "recommendations": recommendations

            }

            self.update_queue.put(
                (1.0, "Completed")
            )

            self.after(
                0,
                self.populate_all_tabs
            )

        except Exception as ex:

            self.after(
                0,
                lambda:
                messagebox.showerror(
                    "Error",
                    str(ex)
                )
            )

    def process_updates(self):

        try:

            while True:

                progress,message = \
                    self.update_queue.get_nowait()

                self.progress.set(
                    progress
                )

                self.log_text.insert(
                    "end",
                    message + "\n"
                )

        except queue.Empty:
            pass

        self.after(
            100,
            self.process_updates
        )

    def populate_all_tabs(self):

        if not self.results:
            return

        self.dashboard_text.delete(
            "1.0",
            "end"
        )

        self.dashboard_text.insert(
            "end",
            json.dumps(
                self.results["workloads"],
                indent=4
            )
        )

        self.hardware_text.delete(
            "1.0",
            "end"
        )

        self.hardware_text.insert(
            "end",
            json.dumps(
                self.results["hardware"],
                indent=4
            )
        )

        self.framework_text.delete(
            "1.0",
            "end"
        )

        self.framework_text.insert(
            "end",
            json.dumps(
                self.results["frameworks"],
                indent=4
            )
        )

        self.benchmark_text.delete(
            "1.0",
            "end"
        )

        self.benchmark_text.insert(
            "end",
            json.dumps(
                self.results["benchmarks"],
                indent=4
            )
        )

        self.capability_text.delete(
            "1.0",
            "end"
        )

        self.capability_text.insert(
            "end",
            json.dumps(
                self.results["workloads"],
                indent=4
            )
        )

        self.recommendation_text.delete(
            "1.0",
            "end"
        )

        self.recommendation_text.insert(
            "end",
            json.dumps(
                self.results["recommendations"],
                indent=4
            )
        )

        self.analyze_btn.configure(
            state="normal"
        )

    def export_reports(self):

        try:

            if not self.results:
                return

            generator = ReportGenerator()

            files = generator.generate_all(
                self.results
            )

            messagebox.showinfo(
                "Success",
                str(files)
            )

        except Exception as ex:

            messagebox.showerror(
                "Export Error",
                str(ex)
            )


def launch_gui():

    app = AnalyzerGUI()

    app.mainloop()


if __name__ == "__main__":

    launch_gui()
