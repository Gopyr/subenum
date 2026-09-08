# SubEnum

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)

SubEnum adalah tool enumerasi subdomain dan HTTP probe cepat berbasis Python. Tool ini secara otomatis memindai subdomain aktif, mengecek respons HTTP/HTTPS, mengekstrak judul halaman HTML, serta mendeteksi teknologi web (*fingerprinting*) yang digunakan.

![SubEnum Terminal Preview](assets/subenum-preview.svg)

---

## Fitur Utama

- **Menu Interaktif**: Cukup jalankan `python3 subenum.py` tanpa argumen untuk menggunakan mode interaktif.
- **Auto HTTP Probe**: Menguji koneksi HTTP & HTTPS secara otomatis.
- **Tech & Title Fingerprinting**: Mengekstrak judul halaman web dan informasi header server (Cloudflare, Nginx, Apache, dsb.).
- **Laporan JSON**: Menyimpan seluruh hasil pemindaian secara terstruktur untuk analisis lanjutan.

---

## Cara Penggunaan

### Mode Interaktif
```bash
python3 subenum.py
```

### Mode Command Line
```bash
python3 subenum.py example.com --output result.json
```

Dengan wordlist kustom:
```bash
python3 subenum.py example.com --wordlist words.txt --output result.json
```

---

## Lisensi

[MIT License](LICENSE) - Bebas digunakan dan dikembangkan oleh komunitas.
