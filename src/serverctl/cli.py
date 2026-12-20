"""Command-line interface for managing Docker Compose projects."""

import argparse
from pathlib import Path
import subprocess
import sys


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="serverctl",
        description="Manage a server using its Docker Compose file.",
    )
    parser.add_argument(
        "-f", "--file", required=True, type=Path, help="path to a Compose file"
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("up", help="start the server in the background")
    commands.add_parser("down", help="stop and remove the server's containers")
    commands.add_parser("status", help="show the server's containers")
    logs = commands.add_parser("logs", help="show container logs")
    logs.add_argument("-f", "--follow", action="store_true", help="follow log output")

    args = parser.parse_args(argv)
    compose_file = args.file.expanduser().absolute()
    if not compose_file.is_file():
        parser.error(f"Compose file does not exist or is not a file: {args.file}")

    actions = {
        "up": ["up", "-d"],
        "down": ["down"],
        "status": ["ps"],
        "logs": ["logs"] + (["--follow"] if getattr(args, "follow", False) else []),
    }
    command = ["docker", "compose", "--file", str(compose_file), *actions[args.command]]
    try:
        result = subprocess.run(command, check=False)
    except OSError as exc:
        print(f"serverctl: unable to run Docker Compose: {exc}", file=sys.stderr)
        return 1
    return result.returncode if result.returncode >= 0 else 128 - result.returncode
