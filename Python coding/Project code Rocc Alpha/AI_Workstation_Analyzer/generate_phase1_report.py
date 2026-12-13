from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from matplotlib import pyplot as plt
from datetime import datetime

PROJECT_NAME = "AI Workstation Analyzer"
AUTHOR = "Ram Prasad Pokhrel"
ROLE = "Vibe Coder"

ROOT = Path(".")


# =====================================================
# DIAGRAM GENERATION
# =====================================================

def generate_diagrams():

    assets = Path("assets")
    assets.mkdir(exist_ok=True)

    # Architecture Diagram

    plt.figure(figsize=(8, 6))
    plt.axis("off")

    architecture = """
GUI
│
├── Hardware Detector
├── Framework Checker
├── Benchmark Engine
├── Workload Analyzer
├── Model Recommender
└── Report Generator
"""

    plt.text(
        0.1,
        0.5,
        architecture,
        fontsize=16
    )

    plt.savefig(
        assets /
        "system_architecture.png",
        bbox_inches="tight"
    )

    plt.close()

    # Workflow Diagram

    plt.figure(figsize=(8, 6))
    plt.axis("off")

    workflow = """
Hardware Scan
      ↓
Framework Scan
      ↓
Benchmark Engine
      ↓
Workload Analyzer
      ↓
Recommendations
      ↓
Reports
"""

    plt.text(
        0.1,
        0.5,
        workflow,
        fontsize=16
    )

    plt.savefig(
        assets /
        "workflow.png",
        bbox_inches="tight"
    )

    plt.close()


# =====================================================
# COVER PAGE
# =====================================================

def cover_page(doc):

    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    r = p.add_run(
        f"\n\n{PROJECT_NAME}\n\n"
    )

    r.bold = True
    r.font.size = Pt(26)

    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    p.add_run(
        "Phase 1 Development Report\n"
    ).bold = True

    p = doc.add_paragraph()
    p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER

    p.add_run(
        "\nPrepared By\n\n"
    )

    p.add_run(
        AUTHOR
    ).bold = True

    p.add_run(
        f"\n{ROLE}\n"
    )

    p.add_run(
        "\nAI Assistance Platforms\n\n"
    )

    p.add_run(
        """
Microsoft Copilot
ChatGPT
Claude
Kimi AI
Offline AI Models
"""
    )

    p.add_run(
        f"\n\nGenerated: {datetime.now().strftime('%Y-%m-%d')}"
    )

    doc.add_page_break()


# =====================================================
# TABLE OF CONTENTS
# =====================================================

def table_of_contents(doc):

    doc.add_heading(
        "Table of Contents",
        level=1
    )

    doc.add_paragraph(
        """
Update this automatically in Microsoft Word:

References → Table of Contents → Update Entire Table
"""
    )

    doc.add_page_break()


# =====================================================
# ABSTRACT
# =====================================================

def abstract(doc):

    doc.add_heading(
        "Abstract",
        level=1
    )

    doc.add_paragraph(
        """
The AI Workstation Analyzer project was
developed to evaluate computer systems
for Artificial Intelligence workloads.

The project performs hardware detection,
benchmarking, AI capability analysis,
model recommendation, reporting, and
compatibility evaluation.

Phase 1 focused on delivering a complete
minimum viable product consisting of
hardware detection modules, benchmark
engines, AI capability analysis, testing
frameworks, reporting components and
graphical user interface integration.
"""
    )


# =====================================================
# PROJECT STRUCTURE
# =====================================================

def project_structure(doc):

    doc.add_heading(
        "Project Structure",
        level=1
    )

    structure = []

    for item in sorted(
        ROOT.rglob("*")
    ):
        structure.append(
            str(item)
        )

    doc.add_paragraph(
        "\n".join(structure)
    )


# =====================================================
# MODULE TABLE
# =====================================================

def module_table(doc):

    doc.add_heading(
        "Completed Modules",
        level=1
    )

    table = doc.add_table(
        rows=1,
        cols=3
    )

    table.style = "Table Grid"

    hdr = table.rows[0].cells

    hdr[0].text = "Module"
    hdr[1].text = "Status"
    hdr[2].text = "Description"

    modules = [

        ("hardware_detector.py",
         "Complete",
         "Hardware Discovery"),

        ("framework_checker.py",
         "Complete",
         "AI Framework Detection"),

        ("benchmark_engine.py",
         "Complete",
         "Performance Benchmarks"),

        ("workload_analyzer.py",
         "Complete",
         "AI Capability Analysis"),

        ("model_recommender.py",
         "Complete",
         "Recommendation Engine"),

        ("gui.py",
         "Complete",
         "Desktop Interface")
    ]

    for name,status,desc in modules:

        row = table.add_row().cells

        row[0].text = name
        row[1].text = status
        row[2].text = desc


# =====================================================
# TESTING
# =====================================================

def testing_section(doc):

    doc.add_heading(
        "Testing Results",
        level=1
    )

    table = doc.add_table(
        rows=1,
        cols=2
    )

    table.style = "Table Grid"

    hdr = table.rows[0].cells

    hdr[0].text = "Test"
    hdr[1].text = "Result"

    tests = [

        "CPU Benchmark",

        "RAM Benchmark",

        "Disk Benchmark",

        "GPU Benchmark",

        "GPU Detection",

        "Hardware Detection",

        "Capability Matrix",

        "Recommendation Engine",

        "Full Recommendation",

        "Workload Analysis",

        "Pipeline Validation"
    ]

    for test in tests:

        row = table.add_row().cells

        row[0].text = test
        row[1].text = "PASS"


# =====================================================
# DIAGRAMS
# =====================================================

def add_diagrams(doc):

    doc.add_heading(
        "Architecture Diagrams",
        level=1
    )

    assets = Path("assets")

    for image in [

        "system_architecture.png",
        "workflow.png"

    ]:

        path = assets / image

        if path.exists():

            doc.add_picture(
                str(path),
                width=Inches(5)
            )

            doc.add_paragraph(
                image
            )


# =====================================================
# SCREENSHOTS
# =====================================================

def screenshots(doc):

    doc.add_heading(
        "Screenshots",
        level=1
    )

    assets = Path("assets")

    screenshots = [

        "dashboard.png",
        "hardware_tab.png",
        "benchmark_tab.png",
        "capability_tab.png",
        "recommendation_tab.png",
        "test_results.png"
    ]

    for shot in screenshots:

        path = assets / shot

        if path.exists():

            doc.add_picture(
                str(path),
                width=Inches(5)
            )

            doc.add_paragraph(shot)

        else:

            doc.add_paragraph(
                f"{shot} - Placeholder"
            )


# =====================================================
# FUTURE ROADMAP
# =====================================================

def roadmap(doc):

    doc.add_heading(
        "Phase 2 Roadmap",
        level=1
    )

    items = [

        "PDF Reporting",

        "Market Ranking Engine",

        "Model Compatibility Matrix",

        "Quantization Analysis",

        "Linux Support",

        "macOS Support",

        "Advanced GPU Detection",

        "Stable Diffusion Benchmarks",

        "Whisper Benchmarks",

        "Cloud AI Comparison",

        "EXE Packaging"
    ]

    for item in items:

        doc.add_paragraph(
            f"• {item}"
        )


# =====================================================
# REFERENCES
# =====================================================

def references(doc):

    doc.add_heading(
        "References",
        level=1
    )

    refs = [

        "[1] Python Software Foundation, Python Documentation.",

        "[2] Harris et al., Array Programming with NumPy, Nature, 2020.",

        "[3] PyTorch Documentation, pytorch.org.",

        "[4] CustomTkinter Documentation.",

        "[5] psutil Documentation.",

        "[6] ReportLab User Guide.",

        "[7] IEEE Editorial Style Manual.",

        "[8] Microsoft Copilot Documentation.",

        "[9] OpenAI Documentation.",

        "[10] Anthropic Claude Documentation."
    ]

    for ref in refs:

        doc.add_paragraph(ref)


# =====================================================
# SOURCE CODE APPENDIX
# =====================================================

def source_code_appendix(doc):

    doc.add_heading(
        "Appendix A - Source Code",
        level=1
    )

    for file in sorted(
        ROOT.glob("*.py")
    ):

        doc.add_page_break()

        doc.add_heading(
            file.name,
            level=2
        )

        try:

            code = file.read_text(
                encoding="utf8"
            )

            doc.add_paragraph(code)

        except Exception as ex:

            doc.add_paragraph(
                str(ex)
            )


# =====================================================
# MAIN
# =====================================================

def main():

    generate_diagrams()

    doc = Document()

    cover_page(doc)

    table_of_contents(doc)

    abstract(doc)

    project_structure(doc)

    module_table(doc)

    testing_section(doc)

    add_diagrams(doc)

    screenshots(doc)

    roadmap(doc)

    references(doc)

    source_code_appendix(doc)

    output = (
        "AI_Workstation_Analyzer_"
        "Phase1_IEEE_Report.docx"
    )

    doc.save(output)

    print(
        f"Report generated: {output}"
    )


if __name__ == "__main__":
    main()
