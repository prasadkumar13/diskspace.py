# diskspace.py — Disk Space Analyzer

A fast, pure-standard-library Python CLI tool that scans any folder or drive, calculates cumulative folder sizes, and reports the largest folders and files.

## What It Does

- Recursively scans a directory tree using `os.walk`
- Gracefully skips files or folders with permission errors and reports how many were skipped
- Displays progress every 1,000 files (`scanned 5000 files...`)
- Lists the **Top 15 biggest folders** (including all nested subfolders) and **Top 10 biggest files** in human-readable units (`B`, `KB`, `MB`, `GB`)

## How to Run

```bash
python diskspace.py
```

## Example Report

```text
=== diskspace.py — Disk Space Analyzer ===

Enter folder or drive path to scan: E:\Projects\Sample
Scanning E:\Projects\Sample...

============================================================
Scan Report for: E:\Projects\Sample
Total Size  : 26.00 MB
Total Files : 3
Skipped     : 0 (permission/access errors)
============================================================

Top 15 Biggest Folders:
------------------------------------------------------------
   1.   26.00 MB  E:\Projects\Sample
   2.   25.00 MB  E:\Projects\Sample\media
   3.   20.00 MB  E:\Projects\Sample\media\videos
   4.    1.00 MB  E:\Projects\Sample\docs

Top 10 Biggest Files:
------------------------------------------------------------
   1.   20.00 MB  E:\Projects\Sample\media\videos\clip.bin
   2.    5.00 MB  E:\Projects\Sample\media\image.bin
   3.    1.00 MB  E:\Projects\Sample\docs\notes.bin
```
