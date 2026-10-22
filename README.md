# SubEnum

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)

SubEnum menghitung subdomain dan melakukan HTTP probe dalam satu kali jalan. Ia memindai subdomain aktif, mengecek respons HTTP/HTTPS, mengambil judul halaman HTML, dan mendeteksi teknologi web yang dipakai (*fingerprinting*).

![SubEnum Terminal Preview](assets/subenum-preview.svg)

## Fitur

- Jalankan `python3 subenum.py` tanpa argumen untuk mode interaktif.
- HTTP probe otomatis untuk koneksi HTTP dan HTTPS.
- Mengambil judul halaman dan header server (Cloudflare, Nginx, Apache, dsb.).
- Hasil pemindaian disimpan dalam JSON.

## Cara Penggunaan

Mode interaktif:
```bash
python3 subenum.py
```

Mode command line:
```bash
python3 subenum.py example.com --output result.json
```

Dengan wordlist kustom:
```bash
python3 subenum.py example.com --wordlist words.txt --output result.json
```

## Lisensi

[MIT License](LICENSE)
