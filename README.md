# Log Analyzer CLI

A command-line tool that analyzes log files and generates summary reports.

## Features

- Counts total lines
- Counts INFO, WARNING, and ERROR entries
- Optional custom output file
- Optional JSON export

## Usage

Basic usage:

python analyzer.py logfile.txt

Custom output file:

python analyzer.py logfile.txt --output result.txt

Export JSON:

python analyzer.py logfile.txt --json

Both:

python analyzer.py logfile.txt --output result.txt --json

## Technologies

- Python
- argparse
- JSON handling
