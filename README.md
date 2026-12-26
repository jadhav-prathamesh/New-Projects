<div align="center">

<img src="assets/banner.svg" width="100%" alt="DevOps Incident Analyzer Banner"/>

<br/>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=06B6D4&center=true&vCenter=true&width=680&height=44&lines=Zero%20External%20Dependencies%20%C2%B7%20Pure%20Python%20Stdlib;Auto-Detects%20Text%2C%20JSONL%20%26%20Cisco%20ASA%20Logs;CLI%20%28text%20%2F%20json%20%2F%20markdown%29%20%2B%20Built-in%20Web%20UI" alt="DevOps Incident Analyzer Typing Animation"/>

<br/>

[![CI](https://github.com/jadhav-prathamesh/New-Projects/actions/workflows/ci.yml/badge.svg?style=for-the-badge)](https://github.com/jadhav-prathamesh/New-Projects/actions/workflows/ci.yml)
[![Tests](https://img.shields.io/badge/tests-8%20passing-10b981?style=for-the-badge&logo=pytest&logoColor=white)](tests/test_analyzer.py)
[![Explore the diagram](https://img.shields.io/badge/Explore%20the%20diagram-GitDiagram-6d28d9?style=for-the-badge&logo=mermaid&logoColor=white)](https://gitdiagram.com/jadhav-prathamesh/New-Projects)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](pyproject.toml)
[![Dependencies](https://img.shields.io/badge/dependencies-0%20(stdlib)-06b6d4?style=for-the-badge)](pyproject.toml)
[![License](https://img.shields.io/badge/License-Apache%202.0-f59e0b?style=for-the-badge)](LICENSE)

<br/>

**Turn noisy application, JSON, or Cisco ASA firewall logs into prioritized incident triage reports in milliseconds — zero external dependencies, no LLM required.**

[📐 **Architecture**](#-architecture) &nbsp;·&nbsp;
[⚙️ **Quick Start**](#-quick-start) &nbsp;·&nbsp;
[📊 **Verified Output**](#-verified-cli-output) &nbsp;·&nbsp;
[🔧 **CLI Options**](#-cli-options--configuration) &nbsp;·&nbsp;
[⚠️ **Notes**](#-limitations--repo-note)

</div>

---

## 🎯 The Problem

During an incident, engineers often need fast, deterministic triage over raw log files without spinning up an LLM, installing heavy packages, or sending logs to third-party APIs. This tool uses **Python's standard library only** to auto-detect log formats, apply **5 targeted incident rules + an aggregate error-density detector**, rank top failing components, and export results as **text, JSON, or Markdown** (via CLI or built-in Web UI).

---

## 📐 Architecture

```mermaid
flowchart LR
    classDef input fill:#334155,stroke:#94a3b8,color:#ffffff,stroke-width:1.5px
    classDef adapter fill:#0369a1,stroke:#7dd3fc,color:#ffffff,stroke-width:1.5px
    classDef rules fill:#6d28d9,stroke:#c4b5fd,color:#ffffff,stroke-width:2px
    classDef out fill:#047857,stroke:#6ee7b7,color:#ffffff,stroke-width:1.5px

    Logs["Raw Log File / Upload<br/>text, JSONL, Cisco ASA"]:::input
    Adapters["adapters.py<br/>Auto-detect &amp; normalize"]:::adapter
    Rules["rules.py<br/>5 regex rules +<br/>error-rate threshold"]:::rules
    Engine["log_analyzer.py<br/>Aggregate &amp; rank severity"]:::adapter
    CLI["CLI Output<br/>text / json / markdown"]:::out
    Web["Built-in Web UI<br/>--web (stdlib http)"]:::out

    Logs --> Adapters --> Rules --> Engine
    Engine --> CLI
    Engine --> Web
```

---

## ⚙️ Quick Start

```bash
git clone https://github.com/jadhav-prathamesh/New-Projects.git
cd New-Projects

# Zero runtime dependencies required!
python log_analyzer.py sample_logs.txt
python log_analyzer.py cisco_asa_sample.txt --format json
python log_analyzer.py json_logs_sample.jsonl --format markdown

# Built-in Web UI
python log_analyzer.py --web --port 8000

# Run unit tests (requires pytest)
python -m pytest tests/ -v
```

### Run with Docker *(optional)*

```bash
docker build -t devops-incident-analyzer .
docker run --rm -p 8000:8000 devops-incident-analyzer
```

> *Note:* Docker is not installed on the authoring machine, so verify `docker build` in a Docker-enabled environment.

---

## 📊 Verified CLI Output

| Sample File | Auto-Detected Adapter | Lines | Error Ratio | Detected Issues |
| :--- | :---: | :---: | :---: | :--- |
| `sample_logs.txt` | `text` | `12` | `75.0%` | Disk full (`CRITICAL`), OOM (`CRITICAL`), High errors (`HIGH`), Timeouts (`HIGH`), Conn refused (`HIGH`), Auth (`MEDIUM`) |
| `cisco_asa_sample.txt` | `cisco-asa` | `5` | `60.0%` | Disk full (`CRITICAL`), High errors (`HIGH`), Conn refused (`HIGH`), Timeout (`HIGH`), Auth (`MEDIUM`) |
| `json_logs_sample.jsonl` | `json` | `5` | `80.0%` | Disk full (`CRITICAL`), OOM (`CRITICAL`), High errors (`HIGH`), Timeout (`HIGH`), Auth (`MEDIUM`) |

---

## 🔧 CLI Options & Configuration

No API keys or `.env` files are required.

| Option | Default | Purpose |
| :--- | :--- | :--- |
| `logfile` | *(required in CLI mode)* | Path to log file |
| `--format` | `text` | Output format: `text`, `json`, or `markdown` |
| `--adapter` | `auto` | Force parser: `auto`, `text`, `json`, or `cisco-asa` |
| `--web` | `false` | Launch built-in stdlib Web UI |
| `--host` / `--port` | `127.0.0.1` / `8000` | Web UI bind address and port |

### Detection Rules (`rules.py`)
`disk_full` (`CRITICAL`) · `out_of_memory` (`CRITICAL`) · `timeout` (`HIGH`) · `connection_refused` (`HIGH`) · `authentication_failure` (`MEDIUM`) · plus aggregate error concentration (`>= 5` errors or `>= 20%` error ratio → `HIGH`).

---

## 📂 Project Structure

```text
.
├── .github/workflows/ci.yml        # pytest + CLI smoke checks on all 3 sample files
├── adapters.py                     # auto / text / json / cisco-asa log parsers
├── rules.py                        # 5 regex incident detection rules + thresholds
├── log_analyzer.py                 # CLI + built-in stdlib HTTP Web UI
├── sample_logs.txt                 # Synthetic generic text log sample (12 lines)
├── cisco_asa_sample.txt            # Synthetic Cisco ASA sample (5 lines, RFC1918 IPs)
├── json_logs_sample.jsonl          # Synthetic JSONL log sample (5 lines)
├── tests/test_analyzer.py          # 8 unit & CLI integration tests
├── Dockerfile                      # Optional container for Web UI
├── pyproject.toml                  # Zero-dependency Apache-2.0 metadata
├── LICENSE                         # Apache License 2.0
└── Marketing_Insights_for_E_Commerce_Company_solution.ipynb  # Unrelated Colab notebook (kept intact)
```

## ⚠️ Limitations & Repo Note

- **Deterministic regex matching only:** Fast and explainable, but won't detect novel/unseen failure modes that don't match `rules.py` or error-rate thresholds.
- **Unrelated notebook in root:** `Marketing_Insights_for_E_Commerce_Company_solution.ipynb` is an unrelated Colab notebook kept intact here (not part of the log analyzer).
- **Generic repository name (`New-Projects`):** Retained to preserve existing links.

---

<div align="center">

Built by [Prathamesh Jadhav](https://github.com/jadhav-prathamesh) · [LinkedIn](https://www.linkedin.com/in/prathmesh--jadhav) · [Apache 2.0 License](LICENSE)

<sub><em>Instant deterministic triage when dependencies aren't an option.</em></sub>

</div>
