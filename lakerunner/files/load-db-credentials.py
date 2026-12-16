"""Load selected GKE CSI credentials, then start LakeRunner."""

import os
import sys
from pathlib import Path


def main():
    command = sys.argv[1:]
    files = {}
    if command[0] == "--admin-key":
        files["ADMIN_INITIAL_API_KEY"] = Path("/var/run/lakerunner-admin/ADMIN_INITIAL_API_KEY")
        command = command[1:]
    if command[0] == "--skip-db":
        command = command[1:]
    else:
        directory = Path("/var/run/lakerunner-db")
        files.update((name, directory / name) for name in ("LRDB_PASSWORD", "CONFIGDB_PASSWORD"))
    for name, path in files.items():
        try:
            value = path.read_bytes()
            if not value or b"\x00" in value:
                raise ValueError("invalid environment variable value")
        except (OSError, ValueError):
            sys.exit(f"Missing or invalid database credential file: {name}")
        os.environb[name.encode("ascii")] = value
    os.execv(command[0], command)


if __name__ == "__main__":
    main()
