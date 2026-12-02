"""Kamus terpusat pemetaan kata kunci .jawa ke Python."""

# Pemetaan frasa dua kata (token berurutan di baris yang sama) -> Python
MULTI_KEYWORDS: dict[tuple[str, str], str] = {
    ("utawa", "yen"): "elif",
    ("utawa", "nek"): "elif",
    ("yen", "ora"): "else",
    ("nek", "ora"): "else",
}

KEYWORDS: dict[str, str] = {
    # Kontrol Alur
    "nek": "if",
    "yen": "if",
    "nek_ora": "elif",
    "liyane": "else",
    "baleni": "for",
    "ing": "in",
    "sajrone": "while",
    "mandeg": "break",
    "lanjut": "continue",
    "liwat": "pass",
    # Fungsi & OOP
    "gawe": "def",
    "balekke": "return",
    "kelas": "class",
    "iki": "self",
    # Logika & Nilai
    "bener": "True",
    "salah": "False",
    "suwung": "None",
    "karo": "and",
    "utawa": "or",
    "dudu": "not",
    "iku": "is",
    # Error Handling & Import
    "nyoba": "try",
    "nompo": "except",
    "akhire": "finally",
    "uncal": "raise",
    "jupuk": "import",
    "saka": "from",
    "dadi": "as",
    "nganggo": "with",
    # Fungsi Bawaan (Built-ins)
    "tampilke": "print",
    "omong": "print",
    "takon": "input",
    "rentang": "range",
    "dawane": "len",
    "angka": "int",
    "desimal": "float",
    "teks": "str",
    "daftar": "list",
    "kamus": "dict",
    "tipe": "type",
}
