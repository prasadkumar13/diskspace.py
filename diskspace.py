import os


def format_size(size_bytes):
    """Convert a byte count into a human-readable string (B, KB, MB, GB)."""
    units = ["B", "KB", "MB", "GB"]
    size = float(size_bytes)
    for unit in units[:-1]:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{size:.2f} {units[-1]}"


def scan(path):
    """Walk the directory tree and collect file sizes, folder totals, and skips."""
    root_abs = os.path.abspath(path)
    total_size = 0
    total_files = 0
    skipped = 0
    folder_sizes = {}
    files = []

    def on_walk_error(_err):
        nonlocal skipped
        skipped += 1

    for current_dir, _dirs, filenames in os.walk(root_abs, onerror=on_walk_error):
        current_abs = os.path.abspath(current_dir)
        folder_sizes.setdefault(current_abs, 0)

        for name in filenames:
            full_path = os.path.join(current_abs, name)
            try:
                size = os.path.getsize(full_path)
            except (PermissionError, OSError):
                skipped += 1
                continue

            total_size += size
            total_files += 1
            files.append((size, full_path))

            # Add this file's size to its folder and every ancestor up to root_abs
            folder = current_abs
            while True:
                folder_sizes[folder] = folder_sizes.get(folder, 0) + size
                if folder == root_abs:
                    break
                parent = os.path.dirname(folder)
                if parent == folder:
                    break
                folder = parent

            if total_files % 1000 == 0:
                print(f"scanned {total_files} files...", flush=True)

    return {
        "root": root_abs,
        "total_size": total_size,
        "total_files": total_files,
        "skipped": skipped,
        "folder_sizes": folder_sizes,
        "files": files,
    }


def print_report(result):
    """Display total size, top 15 biggest folders, and top 10 biggest files."""
    print("\n" + "=" * 60)
    print(f"Scan Report for: {result['root']}")
    print(f"Total Size  : {format_size(result['total_size'])}")
    print(f"Total Files : {result['total_files']}")
    print(f"Skipped     : {result['skipped']} (permission/access errors)")
    print("=" * 60)

    # Top 15 biggest folders
    top_folders = sorted(
        result["folder_sizes"].items(),
        key=lambda item: item[1],
        reverse=True,
    )[:15]

    print("\nTop 15 Biggest Folders:")
    print("-" * 60)
    if not top_folders:
        print("  (none)")
    else:
        for idx, (folder_path, size) in enumerate(top_folders, start=1):
            print(f"  {idx:>2}. {format_size(size):>10}  {folder_path}")

    # Top 10 biggest files
    top_files = sorted(
        result["files"],
        key=lambda item: item[0],
        reverse=True,
    )[:10]

    print("\nTop 10 Biggest Files:")
    print("-" * 60)
    if not top_files:
        print("  (none)")
    else:
        for idx, (size, file_path) in enumerate(top_files, start=1):
            print(f"  {idx:>2}. {format_size(size):>10}  {file_path}")
    print()


def main():
    """Run the interactive diskspace.py prompt loop."""
    print("=== diskspace.py — Disk Space Analyzer ===")

    while True:
        while True:
            target = input("\nEnter folder or drive path to scan: ").strip().strip('"')
            if target and os.path.exists(target) and os.path.isdir(target):
                break
            print("Path does not exist or is not a folder. Please try again.")

        print(f"Scanning {os.path.abspath(target)}...")
        result = scan(target)
        print_report(result)

        again = input("scan another path? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
