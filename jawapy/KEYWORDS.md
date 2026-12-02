# Kamus Kata Kunci JawaPy (`.jawa` -> Python)

Berikut daftar lengkap pemetaan kata kunci dan fungsi bawaan pada JawaPy.

## 1. Kontrol Alur

| Kata Kunci `.jawa` | Python | Keterangan |
| --- | --- | --- |
| `nek` / `yen` | `if` | Percabangan kondisi |
| `utawa yen` / `utawa nek` / `nek_ora` | `elif` | Percabangan kondisi lanjutan |
| `yen ora` / `nek ora` / `liyane` | `else` | Cabang alternatif |
| `baleni` | `for` | Perulangan `for` |
| `ing` | `in` | Operator keanggotaan / iterasi |
| `sajrone` | `while` | Perulangan `while` |
| `mandeg` | `break` | Menghentikan perulangan |
| `lanjut` | `continue` | Melanjutkan ke iterasi berikutnya |
| `liwat` | `pass` | Pernyataan kosong (*no-op*) |

## 2. Fungsi & OOP

| Kata Kunci `.jawa` | Python | Keterangan |
| --- | --- | --- |
| `gawe` | `def` | Mendefinisikan fungsi atau method |
| `balekke` | `return` | Mengembalikan nilai dari fungsi |
| `kelas` | `class` | Mendefinisikan class |
| `iki` | `self` | Referensi instance pada method class |

> Catatan: `lambda` tetap didukung langsung sebagaimana di Python.

## 3. Logika & Nilai

| Kata Kunci `.jawa` | Python | Keterangan |
| --- | --- | --- |
| `bener` | `True` | Nilai boolean benar |
| `salah` | `False` | Nilai boolean salah |
| `suwung` | `None` | Nilai kosong (`None`) |
| `karo` | `and` | Operator logika AND |
| `utawa` | `or` | Operator logika OR |
| `dudu` | `not` | Operator logika NOT |
| `iku` | `is` | Operator identitas (`is`) |

## 4. Error Handling & Import

| Kata Kunci `.jawa` | Python | Keterangan |
| --- | --- | --- |
| `nyoba` | `try` | Memulai blok `try` |
| `nompo` | `except` | Menangkap pengecualian |
| `akhire` | `finally` | Blok yang selalu dijalankan |
| `uncal` | `raise` | Melempar exception |
| `jupuk` | `import` | Mengimpor modul |
| `saka` | `from` | Mengimpor simbol tertentu dari modul |
| `dadi` | `as` | Memberi alias pada import / exception |
| `nganggo` | `with` | Context manager |

## 5. Fungsi Bawaan (Built-ins)

| Kata Kunci `.jawa` | Python | Keterangan |
| --- | --- | --- |
| `tampilke` / `omong` | `print` | Mencetak output ke terminal |
| `takon` | `input` | Membaca input dari pengguna |
| `rentang` | `range` | Membuat deret angka |
| `dawane` | `len` | Menghitung panjang objek |
| `angka` | `int` | Konversi ke bilangan bulat |
| `desimal` | `float` | Konversi ke bilangan desimal |
| `teks` | `str` | Konversi ke string |
| `daftar` | `list` | Membuat atau konversi ke list |
| `kamus` | `dict` | Membuat atau konversi ke dictionary |
| `tipe` | `type` | Memeriksa tipe objek |
