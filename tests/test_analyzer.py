import json
import subprocess
import sys
from pathlib import Path

import pytest

from adapters import (
    normalize_level,
    parse_cisco_asa_line,
    parse_json_line,
    parse_text_line,
    resolve_adapter,
)

ROOT = Path(__file__).resolve().parent.parent


def test_normalize_level_aliases():
    assert normalize_level("warning") == "WARN"
    assert normalize_level("ERR") == "ERROR"
    assert normalize_level("severe") == "CRITICAL"
    assert normalize_level(None) == "UNKNOWN"


def test_resolve_adapter_auto_detection():
    assert resolve_adapter("auto", '{"level":"INFO"}', "app.log") == "json"
    assert resolve_adapter("auto", "hello", "events.jsonl") == "json"
    assert resolve_adapter("auto", "%ASA-3-106015: Deny TCP", "fw.txt") == "cisco-asa"
    assert resolve_adapter("auto", "2026-04-07 09:00:01 INFO app ok", "app.log") == "text"
    assert resolve_adapter("text", '{"level":"INFO"}', "app.jsonl") == "text"


def test_parsers_extract_fields():
    t = parse_text_line("2026-04-07 09:00:01 ERROR payments Timeout calling orders")
    assert t.level == "ERROR" and t.component == "payments"

    j = parse_json_line('{"timestamp":"2026-04-07T09:00:01","level":"critical","service":"api","msg":"OOM-killed"}')
    assert j.level == "CRITICAL" and j.component == "api" and j.message == "OOM-killed"

    a = parse_cisco_asa_line("Apr 07 2026 09:10:01 branch-fw %ASA-3-106015: Connection refused")
    assert a.level == "ERROR" and a.component == "branch-fw"


@pytest.mark.parametrize(
    ("sample", "expected_adapter"),
    [
        ("sample_logs.txt", "text"),
        ("cisco_asa_sample.txt", "cisco-asa"),
        ("json_logs_sample.jsonl", "json"),
    ],
)
def test_cli_json_output_for_all_samples(sample, expected_adapter):
    proc = subprocess.run(
        [sys.executable, str(ROOT / "log_analyzer.py"), str(ROOT / sample), "--format", "json"],
        capture_output=True,
        text=True,
        check=True,
    )
    payload = json.loads(proc.stdout)
    assert f"[{expected_adapter}]" in payload["source_name"]
    assert payload["lines_processed"] > 0
    assert len(payload["incidents"]) >= 3


def test_cli_markdown_output_renders_headings():
    proc = subprocess.run(
        [sys.executable, str(ROOT / "log_analyzer.py"), str(ROOT / "sample_logs.txt"), "--format", "markdown"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "# Incident Analysis Report" in proc.stdout
    assert "Detected Issues" in proc.stdout


def test_cli_missing_file_returns_nonzero():
    proc = subprocess.run(
        [sys.executable, str(ROOT / "log_analyzer.py"), str(ROOT / "missing_file.log")],
        capture_output=True,
        text=True,
    )
    assert proc.returncode != 0
