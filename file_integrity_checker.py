#!/usr/bin/env python3

import argparse, hashlib, json, os, sys, time
from pathlib import Path

def sha256sum(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def load_db(db_path: Path) -> dict:
    if db_path.exists():
        with open(db_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_db(db_path: Path, data: dict) -> None:
    with open(db_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def init_file(db_path: Path, file_path: Path) -> None:
    db = load_db(db_path)
    db[str(file_path)] = {
        "hash": sha256sum(file_path),
        "ts": int(time.time())
    }
    save_db(db_path, db)
    print(f"[INIT] Stored hash for {file_path}")

def verify_file(db_path: Path, file_path: Path) -> int:
    db = load_db(db_path)
    if str(file_path) not in db:
        print(f"[WARN] No baseline for {file_path}. Run --init first.")
        return 2
    current = sha256sum(file_path)
    baseline = db[str(file_path)]["hash"]
    if current == baseline:
        print(f"[OK] {file_path} matches baseline.")
        return 0
    else:
        print(f"[ALERT] {file_path} hash changed!\n  baseline={baseline}\n  current ={current}")
        return 1

def main():
    p = argparse.ArgumentParser(description="File Integrity Checker using SHA-256")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--init", type=str, help="Initialize baseline for a file")
    g.add_argument("--verify", type=str, help="Verify file against baseline")
    p.add_argument("--db", type=str, default="hashes.json", help="JSON database path")
    args = p.parse_args()

    db = Path(args.db)
    if args.init:
        init_file(db, Path(args.init))
    elif args.verify:
        rc = verify_file(db, Path(args.verify))
        sys.exit(rc)

if __name__ == "__main__":
    main()
