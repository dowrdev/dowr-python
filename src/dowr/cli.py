"""Entry point for the ``dowr`` command."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from dowr import HOMEPAGE, __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dowr",
        description=(
            "Command-line tool for Dowr, the end-to-end AI documentation service. "
            "This early release prints version information only."
        ),
        epilog=f"Learn more at {HOMEPAGE}",
    )
    parser.add_argument(
        "-V", "--version", action="version", version=f"dowr {__version__}"
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    build_parser().parse_args(argv)
    print(f"dowr {__version__}")
    print("Dowr is under active development. See", HOMEPAGE)
    return 0
