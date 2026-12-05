# Grok SQL Evidence Agent — Zero-Dependency Automation Showcase & Testgen SDK

[![CI](https://github.com/A-Raja/grok-sql-evidence-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/A-Raja/grok-sql-evidence-agent/actions/workflows/ci.yml)

> **Notice:** Core corporate VDI browser-control, raw WebSocket CDP transport, native Win32 GDI32 screenshot capture, and pure-stdlib OOXML `.xlsx` reporting modules are maintained in a **private repository**. This public showcase presents live evidence screenshots, system architecture, and the open-source **Zero-Dependency `grok-4.3` SQL Test-Case Generator**.

---

## Captured Execution Evidence

| Desktop UI & Console Control | Automated Query Evidence Capture |
| :---: | :---: |
| ![Athena App UI Preview](docs/screenshots/ATHENA_APP_UI_Preview.png) | ![TC001 Validation Evidence](docs/screenshots/TC001_Validate_Total_Completed_Orders.png) |

---

## Architecture Overview

```mermaid
flowchart LR
    A["Schema Input"] --> B["Grok 4.3 SQL Testgen (grok_sql_testgen.py)"]
    B --> C["CSV Test Suite"]
    C --> D["Private Zero-Dep CDP + Win32 GDI32 Runner"]
    D --> E["Screenshot Evidence & Audit Report"]
```

---

## Quick Start (`grok_sql_testgen.py`)

Zero external `pip` packages required (Python Standard Library only):

```bash
python -m unittest discover -s tests -v
```
