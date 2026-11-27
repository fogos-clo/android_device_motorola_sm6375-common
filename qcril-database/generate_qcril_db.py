#!/usr/bin/env python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-FileCopyrightText: Paranoid Android
# SPDX-License-Identifier: Apache-2.0
#

import os
import re
import sqlite3
import sys

STAGE_RANK = {
    "other": 0,
    "ecc": 1,
    "config": 2,
}


def sql_sort_key(path: str):
    name = os.path.basename(path)
    stage = os.path.basename(os.path.dirname(path))
    match = re.match(r"(\d+(?:\.\d+)?)", name)
    version = float(match.group(1)) if match else 0.0
    return (version, STAGE_RANK.get(stage, 99), name)


def main():
    if len(sys.argv) < 3:
        sys.exit(f"Usage: {sys.argv[0]} <output.db> <sql_files...>")

    out_db = sys.argv[1]
    sql_files = sorted(sys.argv[2:], key=sql_sort_key)

    if os.path.exists(out_db):
        os.remove(out_db)

    conn = sqlite3.connect(out_db)
    try:
        for sql_file in sql_files:
            with open(sql_file, "r", encoding="utf-8", errors="replace") as f:
                conn.executescript(f.read())
        conn.commit()
    finally:
        conn.close()


if __name__ == "__main__":
    main()
