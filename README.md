# Timing Log Parser (Python)

This project parses a text-based timing report (STA-style) and generates:
• A console summary sorted by worst slack
• A CSV report listing clock, startpoint, endpoint, slack, and path delay

The goal is to demonstrate automation and scripting for backend / SoC design workflows.

## How it works
The script extracts fields:
Startpoint, Endpoint, Slack, Path Delay, Clock

Violations (negative slack) are highlighted.

## Run
python3 parse_timing.py

Output is written to the `output/` folder.
