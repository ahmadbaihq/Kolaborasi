"""Formatter pesan error Python ke bahasa Jawa yang ramah."""

import traceback


def _extract_lineno(exc: Exception, filename: str) -> int | None:
    """Mengambil nomor baris relevan dari exception atau traceback."""
    if isinstance(exc, SyntaxError) and exc.lineno is not None:
        return exc.lineno

    tb = exc.__traceback__
    if tb is None:
        return None

    frames = traceback.extract_tb(tb)
    for frame in reversed(frames):
        if frame.filename == filename:
            return frame.lineno

    return frames[-1].lineno if frames else None


def format_error(exc: Exception, filename: str) -> str:
    """Memformat exception menjadi pesan error berbahasa Jawa beserta detail baris."""
    lineno = _extract_lineno(exc, filename)
    loc = f"ing {filename} baris {lineno}" if lineno is not None else f"ing {filename}"

    # IndentationError adalah subclass SyntaxError, jadi harus dicek lebih dulu.
    if isinstance(exc, IndentationError):
        header = f"Spasimu mencong lur (IndentationError) {loc}:"
    elif isinstance(exc, SyntaxError):
        header = f"Salah nulis sintaks lur (SyntaxError) {loc}:"
    elif isinstance(exc, NameError):
        header = f"Variabel utawa fungsi iki durung dikenal (NameError) {loc}:"
    elif isinstance(exc, TypeError):
        header = f"Tipe datane ora cocok (TypeError) {loc}:"
    elif isinstance(exc, ZeroDivisionError):
        header = f"Ora oleh mbagi karo nol lur (ZeroDivisionError) {loc}:"
    elif isinstance(exc, FileNotFoundError):
        header = f"File ora ketemu ing {filename}:"
    else:
        header = f"Ana error pas mlaku ({type(exc).__name__}) {loc}:"

    detail = getattr(exc, "msg", None) or str(exc) or repr(exc)
    return f"{header}\n  -> {detail}"
