import json
from pathlib import Path

OUTPUT_FILE = Path("/app/out.json")


def test_output_file_exists():
    """Success criterion: Create /app/out.json."""
    assert OUTPUT_FILE.exists(), "Expected /app/out.json to be generated."


def test_output_is_valid_json():
    """Success criterion: The output file contains valid JSON."""
    with OUTPUT_FILE.open("r", encoding="utf-8") as f:
        json.load(f)


def test_required_summary_fields_present():
    """Success criterion: The JSON contains the required summary fields."""
    with OUTPUT_FILE.open("r", encoding="utf-8") as f:
        report = json.load(f)

    required_fields = {
        "total_requests",
        "unique_ips",
        "top_path",
    }

    assert required_fields.issubset(report.keys())


def test_summary_values_are_correct():
    """Success criterion: The summary statistics match access.log."""
    with OUTPUT_FILE.open("r", encoding="utf-8") as f:
        report = json.load(f)

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"