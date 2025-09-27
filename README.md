# Network Monitor Tool

[![Python Version](https://img.shields.io/badge/python-3.10+-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A Python-based **network monitoring tool** that provides real-time monitoring of network activity. The tool supports both:

- **Streamlit Web UI** — for interactive dashboards in your browser
- **Tkinter Desktop GUI** — lightweight desktop interface

It collects network statistics (upload/download speeds, bytes sent/received), displays active connections, and stores historical data for analysis.

---

## Features

- Real-time network monitoring (bytes/sec and KB/sec)
- Per-interface statistics (`pernic` mode)
- Historical network data stored in memory
- Active connections listing
- Streamlit web interface
- Tkinter desktop GUI
- CLI interface for quick stats
- Fully Windows-compatible

---

## Prerequisites

- Python 3.10+
- pip (Python package manager)
- Git (optional, if cloning from GitHub)

---

## Installation

1. **Clone the repository (optional)**:

```bash
git clone https://github.com/yourusername/network-monitor-tool.git
cd network-monitor-tool
Create and activate a virtual environment (Windows PowerShell):

# Create virtual environment
python -m venv env

# Activate virtual environment
.\env\Scripts\Activate.ps1
For cmd.exe:

.\env\Scripts\activate.bat
Install dependencies:

pip install -r requirements.txt


Usage
1️⃣ Run Streamlit Web UI
Option A: Using batch file (recommended)

Double-click run_streamlit.bat in the project root. It will automatically:

Activate the virtual environment

Set the PYTHONPATH

Launch the Streamlit web interface in your default browser

Option B: Using PowerShell manually

$env:PYTHONPATH="src"
.\env\Scripts\python.exe -m streamlit run src\netmon\ui_streamlit.py


2️⃣ Run Tkinter Desktop GUI
Option A: Using batch file

Double-click run_tk.bat in the project root.

Option B: Using PowerShell manually

$env:PYTHONPATH="src"
.\env\Scripts\python.exe -m netmon.ui_tk


3️⃣ Command-Line Interface (CLI)

$env:PYTHONPATH="src"
.\env\Scripts\python.exe -m netmon.cli


4️⃣ Run Tests
Install pytest if not already installed:

pip install pytest
Then run tests:

$env:PYTHONPATH="src"
pytest -q

Directory Structure

Network Monitor Tool/
├── env/                     <-- Virtual environment
├── run_streamlit.bat         <-- Launch Streamlit UI
├── run_tk.bat                <-- Launch Tkinter UI
├── requirements.txt          <-- Python dependencies
├── README.md                 <-- This file
├── src/
│   └── netmon/
│       ├── __init__.py
│       ├── sampler.py        <-- Core sampler (background thread + history)
│       ├── connections.py    <-- Active connections listing
│       ├── sniffer.py        <-- Optional packet sniffer (scapy)
│       ├── utils.py          <-- Helper functions (e.g., bytes -> KB/MB)
│       ├── logger.py         <-- Logging/debug helpers
│       ├── cli.py            <-- CLI interface
│       ├── ui_streamlit.py   <-- Streamlit web UI
│       └── ui_tk.py          <-- Tkinter desktop GUI
└── tests/
    └── test_sampler.py       <-- Unit tests for sampler
Contributing
Contributions are welcome! Please open issues or submit pull requests for:

Bug fixes

Feature requests

Performance improvements

License
This project is licensed under the MIT License — see LICENSE for details.

Acknowledgements
psutil — system monitoring in Python

Streamlit — easy web dashboards

Tkinter — Python GUI toolkit
```
