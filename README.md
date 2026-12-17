# Automation Testing SauceDemo (Selenium + pytest)

Pengujian otomatis fitur **Login**, **Keranjang**, dan **Checkout** pada aplikasi latihan
[SauceDemo](https://www.saucedemo.com/) (Swag Labs). SauceDemo memang disediakan untuk
latihan testing; akun uji ditampilkan langsung di halaman login.

Pengelolaan pekerjaan pengujian dan bug dilakukan di Jira (isi tautan project di bawah).

## Lingkungan uji

| Komponen | Versi |
|---|---|
| Sistem operasi | Windows 11 |
| Python | 3.12.0 |
| Selenium | 4.55.0 |
| pytest | 9.2.0 |
| pytest-html | 4.2.0 |
| Browser | Google Chrome 158.0.8127.108 |
| Tanggal uji | 16 Desember 2026 |
| Aplikasi | https://www.saucedemo.com/ |

## Data uji

| Username | Password | Dipakai untuk |
|---|---|---|
| `standard_user` | `secret_sauce` | TC01-TC03, TC05-TC10 |
| `locked_out_user` | `secret_sauce` | TC04 |

## Struktur folder

```
tests/
  conftest.py        fixture browser, base_url, screenshot
  test_login.py      TC01-TC04
  test_cart.py       TC05-TC06
  test_checkout.py   TC07-TC10
reports/             laporan HTML hasil eksekusi
screenshots/         bukti screenshot tiap test case
evidence/            bukti manual dan screenshot Jira
requirements.txt
```

## Daftar test case

| ID | Fitur | Skenario | Jenis | Otomatis |
|---|---|---|---|---|
| TC01 | Login | Login dengan akun valid | Positif | Ya |
| TC02 | Login | Password salah | Negatif | Ya |
| TC03 | Login | Username dan password kosong | Negatif | Ya |
| TC04 | Login | Akun terkunci (`locked_out_user`) | Negatif | Ya |
| TC05 | Keranjang | Tambah produk | Positif | Ya |
| TC06 | Keranjang | Hapus produk | Positif | Ya |
| TC07 | Checkout | Checkout dengan data lengkap | Positif | Ya |
| TC08 | Checkout | Nama depan kosong | Negatif | Ya |
| TC09 | Checkout | Kode pos kosong | Negatif | Ya |
| TC10 | Checkout | Checkout dengan keranjang kosong | Negatif | Ya |

## Cara menjalankan

```
python -m pip install -r requirements.txt
pytest tests -v --html=reports/final-report.html --self-contained-html
```

Screenshot bukti disimpan otomatis di folder `screenshots/`.

## Hasil run terakhir

10 test dijalankan: **9 lolos, 1 gagal (TC10)**.

TC10 gagal karena aplikasi tetap membuka halaman `checkout-step-one.html` saat keranjang
kosong. Hasil yang sama dikonfirmasi lewat pengecekan manual. Temuan ini dicatat sebagai
Bug di Jira. Karena SauceDemo adalah aplikasi latihan, perilaku ini mungkin disengaja
sehingga ditulis sebagai "tidak sesuai ekspektasi umum e-commerce".

## Pembagian tugas

| Anggota | NPM | Tugas |
|---|---|---|
| Agung Trylaksono | 23670107 | (isi tugas dan test case yang dikerjakan) |
| Dhani Cahyo Kurnia Afanndy | 23670151 | (isi tugas dan test case yang dikerjakan) |
| Rizki Haryditya Putra | 23670091 | (isi tugas dan test case yang dikerjakan) |
| Taufuq Mansyur | 23670096 | (isi tugas dan test case yang dikerjakan) |

## Jira

Tautan project: https://agungtrylaksono17.atlassian.net/jira/software/projects/SDT/boards/4

Tautan repository: https://github.com/agungtry17/suacedemo_automation_testing