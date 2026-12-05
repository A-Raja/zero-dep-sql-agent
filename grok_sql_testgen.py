#!/usr/bin/env python3
"""
grok_sql_testgen.py — Zero-Dependency xAI Grok 4.3 SQL Test-Case Generator.

Uses Python Standard Library only (`urllib.request`, `json`, `csv`, `os`) to
synthesize structured SQL QA test suites into CSV format from any schema description.
"""

import csv
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List

XAI_API_URL = "https://api.x.ai/v1/chat/completions"
DEFAULT_MODEL = os.getenv("XAI_MODEL", "grok-4.3")


def write_sql_tests_csv(tests: List[Dict[str, str]], output_csv: Path) -> Path:
    """Write structured SQL QA test rows to a normalized CSV file."""
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["test_id", "description", "sql"])
        writer.writeheader()
        for row in tests:
            writer.writerow({
                "test_id": str(row.get("test_id", "")).strip(),
                "description": str(row.get("description", "")).strip(),
                "sql": str(row.get("sql", "")).strip(),
            })
    return output_csv


def generate_sql_suite_with_grok(
    schema_description: str,
    output_csv: Path,
    model: str = DEFAULT_MODEL,
) -> Path:
    """Call xAI Grok 4.3 to generate positive, boundary, and negative SQL QA tests."""
    api_key = os.getenv("XAI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("XAI_API_KEY environment variable is required.")

    prompt = (
        "Generate 5 Presto/Trino SQL QA test cases for this table schema.\n"
        "Include positive aggregations, null/boundary checks, and 1 deliberate negative query.\n"
        'Return strict JSON: {"tests": [{"test_id": "TC001", "description": "...", "sql": "..."}]}\n\n'
        f"Schema:\n{schema_description}"
    )
    payload = {
        "model": model,
        "temperature": 0.2,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": "You are a Staff Data QA Engineer."},
            {"role": "user", "content": prompt},
        ],
    }
    req = urllib.request.Request(
        XAI_API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
            "User-Agent": "GrokSQLEvidenceShowcase/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            raw = json.loads(resp.read().decode("utf-8"))["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"xAI API HTTP {exc.code}: {exc.read().decode('utf-8', errors='replace')}") from exc

    match = re.search(r"\{.*\}", raw, re.DOTALL)
    tests = json.loads(match.group(0)).get("tests", []) if match else []
    return write_sql_tests_csv(tests, output_csv)
