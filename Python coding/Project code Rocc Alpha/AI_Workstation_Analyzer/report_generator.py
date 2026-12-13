"""
report_generator.py
"""

import json
from pathlib import Path


class ReportGenerator:

    def __init__(self):

        Path(
            "reports"
        ).mkdir(
            exist_ok=True
        )

    def generate_json(
        self,
        data
    ):

        target = (
            Path("reports")
            /
            "report.json"
        )

        with open(
            target,
            "w",
            encoding="utf8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4
            )

        return str(target)

    def generate_html(
        self,
        data
    ):

        target = (
            Path("reports")
            /
            "report.html"
        )

        html = f"""
        <html>

        <body>

        <h1>
        AI Workstation Report
        </h1>

        <pre>
        {json.dumps(data,indent=4)}
        </pre>

        </body>

        </html>
        """

        with open(
            target,
            "w",
            encoding="utf8"
        ) as f:

            f.write(html)

        return str(target)

    def generate_all(
        self,
        data
    ):

        return {

            "json":
                self.generate_json(
                    data
                ),

            "html":
                self.generate_html(
                    data
                )
        }


if __name__ == "__main__":

    report = ReportGenerator()

    files = report.generate_all(
        {
            "test": True
        }
    )

    print(files)
