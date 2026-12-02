# JawaPy

Bahasa pemrograman open-source berekstensi `.jawa` dengan sintaks bahasa Jawa yang berjalan di atas Python.

JawaPy adalah transpiler ringan menggunakan modul `tokenize` bawaan Python (bukan Regex), sehingga kata kunci di dalam string dan komentar tidak akan pernah ikut diterjemahkan secara keliru.

## Fitur Utama

- **Sintaks Bahasa Jawa:** Tulis logika Python memakai kata kunci akrab seperti `nek`, `liyane`, `baleni`, `gawe`, `omong`, dan `balekke`.
- **Zero Runtime Dependency:** Hanya memakai *standard library* Python 3.10+.
- **Aman untuk String & Komentar:** Berbasis `tokenize` Python sehingga isi string dan komentar tetap utuh.
- **Pesan Error Bahasa Jawa:** Error Python umum diformat dengan pesan yang ramah dalam bahasa Jawa, lengkap dengan nomor baris.
- **Cross-Platform:** Berjalan di Windows (PowerShell/CMD), Linux, WSL, dan macOS.

## Instalasi

### Otomatis di Windows (PowerShell)

Jalankan script installer agar paket terpasang sekaligus otomatis mendaftarkan perintah `jawa` ke `User PATH`:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

### Instalasi Lokal (Manual / Virtual Environment)

```bash
pip install -e .
```

Atau dengan dependensi pengembangan (`pytest`):

```bash
pip install -e ".[dev]"
```

### Instalasi via GitHub

```bash
pip install "git+https://github.com/ahmadbaihq/Kolaborasi.git#subdirectory=jawapy"
```

## Contoh Singkat

Simpan kode berikut sebagai `halo.jawa`:

```python
jeneng = "Radit"
umur = 20

omong("Sugeng rawuh,", jeneng)

nek umur >= 17:
    omong("Wis cukup umur lur!")
liyane:
    omong("Durung cukup umur.")
```

Jalankan lewat terminal:

```bash
jawa halo.jawa
```

## Penggunaan CLI

- Jalankan file `.jawa`:
  ```bash
  jawa main.jawa
  ```
- Lihat hasil terjemahan kode Python tanpa mengeksekusi:
  ```bash
  jawa --emit main.jawa
  ```
- Cek versi JawaPy:
  ```bash
  jawa --version
  ```

## Kamus Kata Kunci

Lihat daftar lengkap pemetaan kata kunci `.jawa` ke Python di [KEYWORDS.md](KEYWORDS.md).

## Lisensi

Proyek ini dirilis di bawah lisensi [MIT](LICENSE).
