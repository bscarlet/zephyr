#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""
West misc-flasher wrapper around SparkFun's svl.py uploader for the
SparkFun RedBoard Artemis (DEV-15444).

Invoked automatically by `west flash` as:
    flash_svl.py <build_dir> [extra args...]
"""

import argparse
import glob
import os
import subprocess
import sys


def detect_port() -> str:
    env_port = os.environ.get("ARTEMIS_PORT")
    if env_port:
        return env_port

    patterns = [
        "/dev/cu.wchusbserial*",
        "/dev/cu.usbserial-*",
        "/dev/ttyUSB*",
    ]
    matches = []
    for pat in patterns:
        matches.extend(sorted(glob.glob(pat)))

    if not matches:
        sys.stderr.write(
            "Error: No RedBoard Artemis serial port found.\n"
            "Plug in the board over USB-C, or pass -- --port /dev/cu.<port> "
            "(or set ARTEMIS_PORT).\n"
        )
        sys.exit(1)

    if len(matches) > 1:
        sys.stderr.write(
            f"Multiple serial ports found ({', '.join(matches)}); using {matches[0]}.\n"
            "Pass -- --port <device> or set ARTEMIS_PORT to override.\n"
        )
    return matches[0]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Flash a Zephyr build to SparkFun RedBoard Artemis via SVL"
    )
    parser.add_argument("build_dir", help="Zephyr build directory (passed by west)")
    parser.add_argument(
        "--python",
        default=sys.executable,
        help="Python interpreter to invoke svl.py with (default: current interpreter)",
    )
    parser.add_argument("--port", default=None, help="Serial port (auto-detected if omitted)")
    parser.add_argument(
        "--baud",
        default=os.environ.get("ARTEMIS_BAUD", "921600"),
        help="SVL baud rate (default: 921600)",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Verbose SVL output")
    args = parser.parse_args()

    bin_path = os.path.join(args.build_dir, "zephyr", "zephyr.bin")
    if not os.path.isfile(bin_path):
        sys.stderr.write(f"Error: Firmware binary not found at {bin_path}\n")
        sys.exit(1)

    port = args.port or detect_port()
    svl_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "svl.py")

    cmd = [args.python, svl_script, port, "-f", bin_path, "-b", str(args.baud)]
    if args.verbose:
        cmd.append("-v")

    print(f"Flashing {bin_path} to {port} @ {args.baud} baud...")
    sys.exit(subprocess.call(cmd))


if __name__ == "__main__":
    main()
