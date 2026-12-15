# diskspace.py — Disk Space Analyzer

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Stdlib Only](https://img.shields.io/badge/Dependencies-None%20(stdlib)-green)
![CLI](https://img.shields.io/badge/Interface-CLI-lightgrey)

A fast, pure-standard-library Python CLI tool that scans any folder or drive, calculates cumulative folder sizes, and reports the largest folders and files — so you instantly see what's eating your disk.

Part of the **1000 Projects** series — Python CLI tools carry the `.py` suffix. Day 8 of the daily mini-project streak.

## ✨ Features

- **Recursive Scan** — Walks the whole directory tree with `os.walk`, summing every file.
- **Crash-Proof** — Skips files/folders with permission errors and reports how many were skipped, instead of dying mid-scan.
- **Live Progress** — Prints a progress line every 1,000 files (`scanned 5000 files...`) so big drives don't feel frozen.
- **Top 15 Biggest Folders** — Recursive sizes (nested subfolders included), biggest first.
- **Top 10 Biggest Files** — Full paths of the single largest files hiding in the tree.
- **Human-Readable Sizes** — Everything in `B / KB / MB / GB` via a `format_size()` helper.
- **Scan-Again Loop** — After the report, scan another path without restarting.

## 🛠️ Tech Stack

- **Python 3.10+** — standard library only (`os`), zero installs

## 📁 Project Structure

```text
diskspace.py/
├── diskspace.py   # Main CLI (scan, report, loop)
└── README.md      # Documentation
```

## 🚀 How to Run

```bash
git clone https://github.com/prasadkumar13/diskspace.py.git
cd diskspace.py
python diskspace.py
```

Then enter any folder or drive path, e.g. `E:\` or `C:\Users\<you>\Downloads`.

## 👨‍💻 Author

**Prasad Kumar Pradhan** — CSE (AI & ML) undergraduate at GITA Autonomous College, Bhubaneswar.

- GitHub: [@prasadkumar13](https://github.com/prasadkumar13)
- LinkedIn: [prasad-kumar](https://www.linkedin.com/in/prasad-kumar-b47bb7378)
