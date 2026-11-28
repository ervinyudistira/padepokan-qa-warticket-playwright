# Latihan Automation WarTicket (Playwright Python)

Starter project untuk [Automation Testing Padepokan QA](https://padepokanqa.com/lab-automation).
Kerjakan modul satu per satu, jalankan test-nya sampai hijau, lalu tempel isi file test-nya di langkah **Uji AI**.

## Prasyarat

- Python 3.11 atau lebih baru
- VS Code (atau editor lain)

## Pasang

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Jalankan

```powershell
python -m pytest                                      # semua test, tanpa membuka jendela browser
python -m pytest --headed                             # semua test sambil melihat browser
python -m pytest tests\test_tugas1.py --headed --slowmo 700  # alur pembelian dengan browser terlihat
python -m pytest -k beranda                           # hanya test yang namanya memuat "beranda"
python -m pytest -m smoke                             # hanya test bertanda @pytest.mark.smoke
```

Screenshot dan trace test yang gagal tersimpan di folder `test-results/`.
Buka trace dengan `python -m playwright show-trace test-results/<nama>/trace.zip`.

## Struktur

```text
conftest.py          fixture bersama (fixture warticket membuka WarTicket di ruangmu)
pytest.ini           pengaturan pytest
pages/               Page Object (Modul 8)
tests/               file test, satu file per halaman / fitur
```

## Ruang latihan

WarTicket menyimpan data (akun, stok, pesanan) per **ruang**. Isi `RUANG` di `conftest.py` dengan kode ruang
pribadimu agar test UI dan request API memakai data yang sama. Peserta kelas automation bisa memilih mode
**Bersih** (tanpa bug) atau **Regresi** di halaman Automation Testing (kartu "WarTicket latihanmu").

Akun contoh: `budi@warticket.test` / `Budi12345`.