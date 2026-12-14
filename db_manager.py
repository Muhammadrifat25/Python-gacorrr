# db_manager.py
# Tugas file ini: membaca dan menyimpan data ke file JSON (data.json).
# File ini TIDAK berisi menu, input pengguna, atau aturan aplikasi.

import json
import os

# Alamat file dibuat dari lokasi file program ini,
# jadi aplikasi bisa dijalankan dari folder mana pun.
FOLDER_PROGRAM = os.path.dirname(os.path.abspath(__file__))
FILE_DATA = os.path.join(FOLDER_PROGRAM, "data.json")
FILE_CADANGAN = os.path.join(FOLDER_PROGRAM, "data_rusak.json")

# Kunci yang wajib ada di setiap dictionary peluang kerja
KUNCI_WAJIB = [
    "id", "nama_pekerjaan", "perusahaan", "lokasi",
    "jenis", "gaji", "persyaratan", "status",
]


def data_valid(data):
    """Memeriksa apakah data berbentuk list of dictionary yang lengkap.
    Return True jika valid, False jika tidak."""
    if not isinstance(data, list):
        return False
    for item in data:
        if not isinstance(item, dict):
            return False
        for kunci in KUNCI_WAJIB:
            if kunci not in item:
                return False
        if not isinstance(item["id"], int):
            return False
    return True


def simpan_data(data):
    """Menyimpan list data ke data.json.
    Return True jika berhasil, False jika gagal."""
    try:
        with open(FILE_DATA, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
        return True
    except OSError:
        return False


def tangani_file_rusak():
    """Dipanggil jika isi data.json rusak.
    File lama dicadangkan ke data_rusak.json, lalu dibuat file baru yang kosong.
    Return list kosong supaya program tetap bisa jalan."""
    print("PERINGATAN: isi data.json rusak atau formatnya tidak sesuai.")
    try:
        os.replace(FILE_DATA, FILE_CADANGAN)
        print("File lama disimpan sebagai data_rusak.json (bisa diperbaiki manual).")
    except OSError:
        print("File lama tidak berhasil dicadangkan.")
    simpan_data([])
    print("Program dimulai dengan data kosong.")
    return []


def baca_data():
    """Membaca data dari data.json.
    - File belum ada  -> dibuat file kosong, return [].
    - File rusak      -> dicadangkan, return [].
    - File normal     -> return list of dictionary."""
    try:
        with open(FILE_DATA, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("File data.json belum ada, membuat file baru...")
        simpan_data([])
        return []
    except (json.JSONDecodeError, UnicodeDecodeError):
        return tangani_file_rusak()

    # JSON-nya valid, tapi isinya belum tentu sesuai format aplikasi
    if not data_valid(data):
        return tangani_file_rusak()
    return data
