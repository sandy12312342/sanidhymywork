#!/usr/bin/env python3
"""
website_blocker.py

Usage examples (run as admin/root):
  python website_blocker.py block example.com facebook.com
  python website_blocker.py unblock example.com
  python website_blocker.py list
  python website_blocker.py backup
  python website_blocker.py restore /path/to/backupfile

Behavior:
  - Adds entries mapping domains to 0.0.0.0 to block them.
  - Adds a managed marker block so only entries added by this script are touched on unblock.
  - Creates timestamped backups before modifying hosts.
"""

import argparse
import datetime
import os
import platform
import shutil
import sys
from pathlib import Path

MANAGED_START = "# === WEBSITE-BLOCKER START ===\n"
MANAGED_END = "# === WEBSITE-BLOCKER END ===\n"
REDIRECT = "0.0.0.0"  # use 127.0.0.1 if you prefer

def hosts_path():
    system = platform.system()
    if system == "Windows":
        return Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "drivers" / "etc" / "hosts"
    else:
        return Path("/etc/hosts")

def require_root():
    if platform.system() == "Windows":
        # On Windows, there's no portable os.geteuid; rely on write test
        try:
            p = hosts_path()
            with open(p, "a"):
                pass
        except PermissionError:
            sys.exit("Permission denied: run script as Administrator.")
    else:
        if os.geteuid() != 0:
            sys.exit("Permission denied: run script as root (sudo).")

def backup_hosts(dst_dir: Path = None) -> Path:
    src = hosts_path()
    if not src.exists():
        sys.exit(f"Hosts file not found at {src}")
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    if dst_dir is None:
        dst_dir = Path.cwd()
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / f"hosts_backup_{timestamp}"
    shutil.copy2(src, dst)
    return dst

def read_hosts() -> str:
    with open(hosts_path(), "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def write_hosts(content: str):
    tmp = hosts_path().with_suffix(".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(content)
    # atomic replace where possible
    shutil.move(str(tmp), str(hosts_path()))

def make_block_entries(domains):
    lines = []
    for d in domains:
        d = d.strip()
        if not d:
            continue
        # block naked domain and www.
        lines.append(f"{REDIRECT} {d}\n")
        if not d.startswith("www."):
            lines.append(f"{REDIRECT} www.{d}\n")
    return lines

def block(domains):
    require_root()
    backup = backup_hosts()
    content = read_hosts()
    # remove existing managed block to avoid duplicates; we'll append new managed block
    before, managed, after = split_managed_blocks(content)
    content_clean = before + after
    entries = make_block_entries(domains)
    managed_block = MANAGED_START + "".join(entries) + MANAGED_END
    new_content = content_clean.rstrip() + "\n\n" + managed_block + "\n"
    write_hosts(new_content)
    print(f"Blocked domains: {', '.join(domains)}")
    print(f"Backup created at: {backup}")

def split_managed_blocks(content: str):
    """
    Return tuple (before, managed, after).
    If no managed block present, managed == "" and after == ""
    """
    start_idx = content.find(MANAGED_START)
    if start_idx == -1:
        return content, "", ""
    end_idx = content.find(MANAGED_END, start_idx)
    if end_idx == -1:
        # malformed; treat from start marker to end of file as managed
        before = content[:start_idx]
        managed = content[start_idx:]
        after = ""
    else:
        before = content[:start_idx]
        managed = content[start_idx:end_idx + len(MANAGED_END)]
        after = content[end_idx + len(MANAGED_END):]
    return before, managed, after

def list_blocked():
    content = read_hosts()
    _, managed, _ = split_managed_blocks(content)
    if not managed:
        print("No domains blocked by this tool.")
        return
    # parse lines between markers
    lines = [l.strip() for l in managed.splitlines() if l.strip() and not l.strip().startswith("#")]
    domains = []
    for ln in lines:
        parts = ln.split()
        if len(parts) >= 2:
            domains.append(parts[1])
    if not domains:
        print("No domains blocked by this tool.")
    else:
        print("Blocked domains (as recorded in managed block):")
        for d in domains:
            print(" -", d)

def unblock(domains):
    require_root()
    backup = backup_hosts()
    content = read_hosts()
    before, managed, after = split_managed_blocks(content)
    if not managed:
        # nothing managed; still try to remove any matching lines globally (cautious)
        lines = content.splitlines(keepends=True)
        filtered = []
        removed = 0
        for ln in lines:
            if any(matches_domain_line(ln, d) for d in domains):
                removed += 1
                continue
            filtered.append(ln)
        write_hosts("".join(filtered))
        print(f"Removed {removed} matching lines (no managed block present). Backup: {backup}")
        return

    # Filter managed section to remove only specified domains, keep other managed entries
    managed_lines = managed.splitlines(keepends=True)
    header = [managed_lines[0]] if managed_lines else []
    footer = [managed_lines[-1]] if len(managed_lines) >= 1 else []
    middle = managed_lines[1:-1] if len(managed_lines) > 2 else []
    kept = []
    removed = 0
    for ln in middle:
        if any(matches_domain_line(ln, d) for d in domains):
            removed += 1
            continue
        kept.append(ln)
    if kept:
        new_managed = "".join(header + kept + footer)
        new_content = before + new_managed + after
    else:
        # remove managed block entirely
        new_content = before + after
    write_hosts(new_content)
    print(f"Unblocked domains: {', '.join(domains)} (removed {removed} line(s)). Backup: {backup}")

def matches_domain_line(line: str, domain: str) -> bool:
    ln = line.strip()
    if not ln or ln.startswith("#"):
        return False
    parts = ln.split()
    if len(parts) < 2:
        return False
    return parts[1].lower() == domain.lower() or parts[1].lower() == ("www." + domain.lower())

def restore(backup_path: Path):
    require_root()
    backup_path = Path(backup_path)
    if not backup_path.exists():
        sys.exit(f"Backup file not found: {backup_path}")
    shutil.copy2(backup_path, hosts_path())
    print(f"Restored hosts from {backup_path}")

def main():
    parser = argparse.ArgumentParser(description="Website Blocker (edits hosts file). Requires admin/root.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_block = sub.add_parser("block", help="Block domains")
    p_block.add_argument("domains", nargs="+", help="domains to block (e.g. example.com)")

    p_unblock = sub.add_parser("unblock", help="Unblock domains")
    p_unblock.add_argument("domains", nargs="+", help="domains to unblock (as given to block)")

    p_list = sub.add_parser("list", help="List domains blocked by this tool")

    p_backup = sub.add_parser("backup", help="Create a backup of hosts file")
    p_backup.add_argument("--dir", default=".", help="directory to place backup (default: current dir)")

    p_restore = sub.add_parser("restore", help="Restore hosts file from backup")
    p_restore.add_argument("backup_file", help="path to backup file")

    args = parser.parse_args()
    if args.cmd == "block":
        block(args.domains)
    elif args.cmd == "unblock":
        unblock(args.domains)
    elif args.cmd == "list":
        list_blocked()
    elif args.cmd == "backup":
        p = Path(args.dir)
        bak = backup_hosts(p)
        print("Backup created:", bak)
    elif args.cmd == "restore":
        restore(args.backup_file)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
