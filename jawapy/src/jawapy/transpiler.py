"""Mesin transpiler .jawa ke Python berbasis modul tokenize."""

import io
import tokenize

from .keywords import KEYWORDS, MULTI_KEYWORDS


def transpile(source: str) -> str:
    """Menerjemahkan kode sumber .jawa menjadi kode Python yang valid.

    Mendukung kata kunci tunggal maupun frasa dua kata pada baris yang sama.
    Hanya token bertipe NAME yang cocok yang diganti, sehingga string,
    komentar, angka, dan indentasi tetap utuh.
    """
    if not source:
        return source

    tokens: list[tokenize.TokenInfo | tuple[int, str, tuple[int, int], tuple[int, int], str]] = []
    reader = io.StringIO(source).readline
    raw_tokens = list(tokenize.generate_tokens(reader))

    i = 0
    while i < len(raw_tokens):
        tok = raw_tokens[i]

        # Cek frasa dua kata (mis. "utawa yen" -> "elif", "yen ora" -> "else")
        if i + 1 < len(raw_tokens):
            nxt = raw_tokens[i + 1]
            if (
                tok.type == tokenize.NAME
                and nxt.type == tokenize.NAME
                and tok.end[0] == nxt.start[0]
                and (tok.string, nxt.string) in MULTI_KEYWORDS
            ):
                mapped = MULTI_KEYWORDS[(tok.string, nxt.string)]
                tokens.append((tokenize.NAME, mapped, tok.start, nxt.end, tok.line))
                i += 2
                continue

        if tok.type == tokenize.NAME and tok.string in KEYWORDS:
            tokens.append((tok.type, KEYWORDS[tok.string], tok.start, tok.end, tok.line))
        else:
            tokens.append(tok)
        i += 1

    return tokenize.untokenize(tokens)
