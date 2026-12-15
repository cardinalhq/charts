"""Load the GKE CSI database passwords, then start LakeRunner."""

import os
import sys
from pathlib import Path


def main():
    directory = Path("/var/run/lakerunner-db")
    for name in ("LRDB_PASSWORD", "CONFIGDB_PASSWORD"):
        try:
            value = (directory / name).read_bytes()
            if not value or b"\x00" in value:
                raise ValueError("invalid environment variable value")
        except (OSError, ValueError):
            sys.exit(f"Missing or invalid database credential file: {name}")
        os.environb[name.encode("ascii")] = value
    os.execv(sys.argv[1], sys.argv[1:])


if __name__ == "__main__":
    main()
