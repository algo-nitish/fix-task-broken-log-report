import json
from pathlib import Path


def test_report_file_exists():
    """Criterion 1: The agent writes /app/report.json."""
    assert Path("/app/report.json").exists(), "/app/report.json not found"


def test_report_is_valid_json():
    """Criterion 2: /app/report.json is valid JSON with the three required keys."""
    data = json.loads(Path("/app/report.json").read_text())
    assert isinstance(data, dict), "report.json root must be a JSON object"
    required = {"total_requests", "unique_ips", "top_path"}
    assert required <= data.keys(), f"missing keys: {required - data.keys()}"


def test_total_requests():
    """Criterion 3: total_requests equals 6."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["total_requests"] == 6, f"expected 6, got {data['total_requests']}"


def test_unique_ips():
    """Criterion 4: unique_ips equals 3."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["unique_ips"] == 3, f"expected 3, got {data['unique_ips']}"


def test_top_path():
    """Criterion 5: top_path equals '/index.html'."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data["top_path"] == "/index.html", f"expected '/index.html', got {data['top_path']}"
