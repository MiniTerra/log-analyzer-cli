
import argparse, json, os

class LogAnalyzer:

    def __init__(self, input_file, output_file = None, export_json = False):
        self.input_file = input_file
        self.output_file = output_file or os.path.join("example", "analysis_report.txt")
        self.export_json = export_json

    def analyze(self):
        line_count = 0
        counts = {
            "ERROR": 0,
            "WARNING": 0,
            "INFO": 0
        }

        try:
            with open(self.input_file, "r") as f:
                for line in f:
                    line_count += 1
                    line = line.upper()

                    for level in counts:
                        if level in line:
                            counts[level] += 1

            report_data = {
                "total_lines": line_count,
                **counts
            }

            with open(self.output_file, "w") as o:
                o.write(f"Total lines: {line_count}\n")
                for level, count in counts.items():
                    o.write(f"{level}: {count}\n")

            print("Analysis complete. Report generated")

            if self.export_json:
                json_file = self.output_file.replace(".txt", ".json")
                with open(json_file, "w") as j:
                    json.dump(report_data, j, indent = 4)

                print(f"JSON report saved to {json_file}")

        except FileNotFoundError:
            print(f"The file {self.input_file} cannot be found.")

        except PermissionError:
            print(f"Access denied.")

        except Exception as e:
            print(f"Something went wrong: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description = "Analyze a log file.")
    parser.add_argument("input_file", help = "Path to  log file")
    parser.add_argument("--output", help = "Output report filename")
    parser.add_argument("--json", action = "store_true", help = "Export report as JSON")

    args = parser.parse_args()

    analyzer = LogAnalyzer(
        args.input_file,
        output_file = args.output,
        export_json = args.json
    )
    analyzer.analyze()
