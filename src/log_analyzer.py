import re
from pathlib import Path
from collections import Counter

#Locate the project folder and sample log file
PROJECT_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = PROJECT_DIR / "sample_logs" / "vehicle.log"

#Define the expected log format
LOG_PATTERN = re.compile(
    r"^\[(?P<timestamp>[^\]]+)\]\s+"
    r"\[(?P<level>[A-Z]+)\]\s+"
    r"\[(?P<ecu>[^\]]+)\]\s+"
    r"(?P<message>.*)$"
)

def analyze_log_files(file_path):
    severity_counts = Counter()
    total_lines = 0
    valid_entries = 0
    invalid_entries = 0

    with file_path.open("r",encoding="utf-8") as log_files:
        for line in log_files:
            total_lines += 1
            line = line.strip()

            if not line:
                continue

            match = LOG_PATTERN.match(line)

            if match:
                valid_entries += 1
                log_level = match.group("level")
                severity_counts[log_level] += 1
            else:
                invalid_entries += 1

    return {
    "total_lines": total_lines,
    "valid_entries": valid_entries,
    "invalid_entries": invalid_entries,
    "severity_counts": severity_counts
    }

def display_summary(results):
    print("\n------------LOG ANALYSIS SUMMARY--------")

    print(f"Total lines: {results['total_lines']}")
    print(f"Valid entries: {results['valid_entries']}")
    print(f"Invalid entries: {results['invalid_entries']}")

    print("\n Log Level Breakdown")

    for level, count in sorted(results["severity_counts"].items()):
        print(f"{level:<10}: {count}")

    print("\n-------------------------------------------")

def main():
    if not LOG_FILE.exists():
        print(f"Log file not found: {LOG_FILE}")

        return
    results = analyze_log_files(LOG_FILE)
    display_summary(results)

if __name__ == "__main__":
    main()