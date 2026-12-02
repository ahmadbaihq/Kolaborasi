"""Unit tests untuk JawaPy transpiler, error formatter, dan CLI."""

from pathlib import Path

from jawapy.cli import main
from jawapy.errors import format_error
from jawapy.transpiler import transpile


def test_transpile_basic_keywords():
    source = (
        "gawe tambah(a, b):\n"
        "    balekke a + b\n"
        "\n"
        "nek tambah(2, 3) == 5 karo bener:\n"
        "    baleni i ing rentang(2):\n"
        "        omong(i)\n"
        "liyane:\n"
        "    omong(salah, suwung)\n"
    )
    py_code = transpile(source)

    assert "def tambah(a, b):" in py_code
    assert "return a + b" in py_code
    assert "if tambah(2, 3) == 5 and True:" in py_code
    assert "for i in range(2):" in py_code
    assert "print(i)" in py_code
    assert "else:" in py_code
    assert "print(False, None)" in py_code


def test_strings_and_comments_untouched():
    source = (
        "# nek iki komentar, baleni omong dudu kode\n"
        'teks_uji = "nek iki aja diganti karo bener utawa salah"\n'
        "omong('gawe balekke sajrone')\n"
    )
    py_code = transpile(source)

    assert "# nek iki komentar, baleni omong dudu kode" in py_code
    assert '"nek iki aja diganti karo bener utawa salah"' in py_code
    assert "'gawe balekke sajrone'" in py_code
    assert "print('gawe balekke sajrone')" in py_code


def test_exec_transpiled_code(capsys):
    source = (
        "kelas Kucing:\n"
        "    gawe __init__(iki, jeneng):\n"
        "        iki.jeneng = jeneng\n"
        "    gawe swara(iki):\n"
        '        balekke f"{iki.jeneng}: Meong!"\n'
        "\n"
        'k = Kucing("Mpus")\n'
        "omong(k.swara())\n"
    )
    py_code = transpile(source)
    exec(compile(py_code, "<test>", "exec"), {})

    captured = capsys.readouterr()
    assert captured.out.strip() == "Mpus: Meong!"


def test_cli_rejects_non_jawa_extension(tmp_path: Path, capsys):
    bad_file = tmp_path / "coba.py"
    bad_file.write_text('omong("halo")\n', encoding="utf-8")

    exit_code = main([str(bad_file)])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert ".jawa" in captured.err


def test_cli_emit_and_run_jawa_file(tmp_path: Path, capsys):
    jawa_file = tmp_path / "tes.jawa"
    jawa_file.write_text('nek bener:\n    omong("mlaku")\n', encoding="utf-8")

    emit_code = main(["--emit", str(jawa_file)])
    emit_out = capsys.readouterr().out
    assert emit_code == 0
    assert "if True:" in emit_out
    assert 'print("mlaku")' in emit_out

    run_code = main([str(jawa_file)])
    run_out = capsys.readouterr().out
    assert run_code == 0
    assert run_out.strip() == "mlaku"


def test_format_error_messages():
    assert "Spasimu mencong lur" in format_error(IndentationError("unexpected indent"), "a.jawa")
    assert "Salah nulis sintaks lur" in format_error(SyntaxError("invalid syntax"), "a.jawa")
    assert "Variabel utawa fungsi iki durung dikenal" in format_error(NameError("name 'x' is not defined"), "a.jawa")
    assert "Tipe datane ora cocok" in format_error(TypeError("unsupported operand"), "a.jawa")
    assert "Ora oleh mbagi karo nol lur" in format_error(ZeroDivisionError("division by zero"), "a.jawa")
    fnf_msg = format_error(FileNotFoundError("no such file"), "a.jawa")
    assert "File ora ketemu" in fnf_msg
    assert "FileNotFoundError" not in fnf_msg
    assert "baris" not in fnf_msg


def test_multi_word_keywords_and_yen_syntax(capsys):
    source = (
        "gawe kategori(umur):\n"
        "    yen umur >= 17 utawa umur == 16:\n"
        '        balekke "Dewasa"\n'
        "    utawa yen umur >= 13:\n"
        '        balekke "Remaja"\n'
        "    yen ora:\n"
        '        balekke "Cilik"\n'
        "\n"
        "omong(kategori(20), kategori(14), kategori(8))\n"
        '# komentar: utawa yen karo yen ora aja diganti\n'
        'omong("utawa yen ora")\n'
    )
    py_code = transpile(source)

    assert "if umur >= 17 or umur == 16:" in py_code
    assert "elif umur >= 13:" in py_code
    assert "else:" in py_code
    assert "# komentar: utawa yen karo yen ora aja diganti" in py_code
    assert '"utawa yen ora"' in py_code

    exec(compile(py_code, "<test_multi>", "exec"), {})
    assert capsys.readouterr().out.strip() == "Dewasa Remaja Cilik\nutawa yen ora"
    assert "Ana error pas mlaku" in format_error(ValueError("bad value"), "a.jawa")
