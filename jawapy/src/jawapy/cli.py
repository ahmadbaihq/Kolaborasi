"""Antarmuka baris perintah (CLI) untuk menjalankan file .jawa."""

import argparse
import sys
from pathlib import Path

from . import __version__
from .errors import format_error
from .transpiler import transpile


def build_parser() -> argparse.ArgumentParser:
    """Membuat parser argumen CLI untuk perintah `jawa`."""
    parser = argparse.ArgumentParser(
        prog="jawa",
        description="Jalankan file pemrograman .jawa berbasis Python.",
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Path menuju file .jawa yang akan dijalankan.",
    )
    parser.add_argument(
        "--emit",
        action="store_true",
        help="Tampilkan hasil terjemahan kode Python tanpa mengeksekusinya.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"jawapy {__version__}",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    """Entry point utama CLI `jawa`."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.file:
        parser.print_help()
        return 0

    path = Path(args.file)
    if path.suffix != ".jawa":
        print(
            f"Ekstensi file kudu .jawa lur, dudu '{path.suffix or '(tanpa ekstensi)'}'.",
            file=sys.stderr,
        )
        return 1

    try:
        source = path.read_text(encoding="utf-8")
        py_code = transpile(source)

        if args.emit:
            print(py_code, end="" if py_code.endswith("\n") else "\n")
            return 0

        compiled = compile(py_code, str(path), "exec")
        exec(compiled, {"__name__": "__main__"})
        return 0
    except Exception as exc:
        print(format_error(exc, str(path)), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
