# logika.py
# Tugas file ini: validasi input dan pengolahan data (tambah, cari, ubah, hapus, rekap).
# File ini TIDAK membaca/menyimpan file dan TIDAK menampilkan menu.

# ---------- Data tetap (konstanta) ----------

DAFTAR_JENIS = ["Penuh Waktu", "Paruh Waktu", "Kontrak", "Magang", "Freelance"]
DAFTAR_STATUS = ["Tersedia", "Proses", "Selesai"]

# Dictionary: kunci di data.json -> tulisan yang tampil ke pengguna
LABEL_FIELD = {
    "nama_pekerjaan": "Nama pekerjaan",
    "perusahaan": "Nama perusahaan/penyedia kerja",
    "lokasi": "Lokasi pekerjaan",
    "jenis": "Jenis pekerjaan",
    "gaji": "Gaji/upah",
    "persyaratan": "Persyaratan",
    "status": "Status",
}


# ---------- Fungsi input dan validasi ----------

def input_teks_wajib(pesan):
    """Meminta teks sampai pengguna mengisinya (tidak boleh kosong).
    Return teks yang sudah dirapikan."""
    while True:
        teks = input(pesan).strip()
        if teks != "":
            return teks
        print("Input tidak boleh kosong. Silakan coba lagi.")


def input_angka_positif(pesan):
    """Meminta angka bulat lebih dari 0. Diulang sampai benar.
    Return angka (int)."""
    while True:
        try:
            angka = int(input(pesan))
            if angka > 0:
                return angka
            print("Angka harus lebih dari 0.")
        except ValueError:
            print("Input harus berupa angka bulat (tanpa huruf).")


def input_gaji(pesan):
    """Meminta gaji. Boleh dikosongkan (hasilnya 0 = tidak dicantumkan).
    Jika diisi, harus angka lebih dari 0. Return gaji (int)."""
    while True:
        teks = input(pesan).strip()
        if teks == "":
            return 0
        try:
            gaji = int(teks)
            if gaji > 0:
                return gaji
            print("Gaji harus lebih dari 0 (atau kosongkan jika tidak ada).")
        except ValueError:
            print("Gaji harus berupa angka bulat tanpa titik/koma, contoh: 2500000")


def pilih_dari_daftar(judul, daftar):
    """Menampilkan pilihan bernomor, lalu meminta pengguna memilih nomor.
    Return item yang dipilih (string)."""
    print(judul)
    for i in range(len(daftar)):
        print(f"  {i + 1}. {daftar[i]}")
    while True:
        try:
            pilihan = int(input("Pilih nomor: "))
            if 1 <= pilihan <= len(daftar):
                return daftar[pilihan - 1]
            print(f"Pilihan harus antara 1 sampai {len(daftar)}.")
        except ValueError:
            print("Input harus berupa angka (tanpa huruf).")


def konfirmasi(pesan):
    """Meminta jawaban y (ya) atau t (tidak). Diulang jika jawaban lain.
    Return True jika y, False jika t."""
    while True:
        jawaban = input(pesan + " (y/t): ").strip().lower()
        if jawaban == "y":
            return True
        elif jawaban == "t":
            return False
        print("Ketik y untuk ya atau t untuk tidak.")


def minta_nilai_field(nama_field):
    """Memilih cara input yang cocok untuk satu field.
    Dipakai saat tambah DAN ubah data, supaya kode tidak ditulis dua kali.
    Return nilai yang sudah valid."""
    if nama_field == "jenis":
        return pilih_dari_daftar("Pilih jenis pekerjaan:", DAFTAR_JENIS)
    elif nama_field == "status":
        return pilih_dari_daftar("Pilih status pekerjaan:", DAFTAR_STATUS)
    elif nama_field == "gaji":
        return input_gaji("Gaji/upah per bulan dalam Rupiah (kosongkan jika tidak ada): ")
    else:
        return input_teks_wajib(LABEL_FIELD[nama_field] + ": ")


def pilih_field():
    """Meminta pengguna memilih bagian data yang ingin diubah.
    Return nama kunci field, contoh: "lokasi"."""
    daftar_kunci = list(LABEL_FIELD.keys())
    daftar_label = list(LABEL_FIELD.values())
    label_dipilih = pilih_dari_daftar("Pilih data yang ingin diubah:", daftar_label)
    posisi = daftar_label.index(label_dipilih)
    return daftar_kunci[posisi]


def format_gaji(gaji):
    """Mengubah angka gaji menjadi tulisan, contoh: 2500000 -> 'Rp 2.500.000'.
    Gaji 0 berarti tidak dicantumkan. Return string."""
    if gaji == 0:
        return "Tidak dicantumkan"
    return "Rp " + f"{gaji:,}".replace(",", ".")


# ---------- Fungsi pengolahan data ----------

def buat_id_baru(data):
    """Membuat ID baru = ID terbesar + 1 (data kosong -> 1).
    Tidak memakai len(data) karena bisa menghasilkan ID kembar setelah ada data dihapus.
    Return ID baru (int)."""
    id_terbesar = 0
    for pekerjaan in data:
        if pekerjaan["id"] > id_terbesar:
            id_terbesar = pekerjaan["id"]
    return id_terbesar + 1


def tambah_pekerjaan(data):
    """Meminta semua field, membuat dictionary baru, lalu menambahkannya ke list.
    Return dictionary yang baru dibuat."""
    pekerjaan = {"id": buat_id_baru(data)}
    for nama_field in LABEL_FIELD:
        pekerjaan[nama_field] = minta_nilai_field(nama_field)
    data.append(pekerjaan)
    return pekerjaan


def cari_pekerjaan(data, id_cari):
    """Mencari pekerjaan berdasarkan ID.
    Return dictionary jika ketemu, None jika tidak ada."""
    for pekerjaan in data:
        if pekerjaan["id"] == id_cari:
            return pekerjaan
    return None


def ubah_pekerjaan(data, id_cari, nama_field, nilai_baru):
    """Mengubah satu field pada pekerjaan dengan ID tertentu.
    Return True jika berhasil, False jika ID tidak ditemukan."""
    pekerjaan = cari_pekerjaan(data, id_cari)
    if pekerjaan is None:
        return False
    pekerjaan[nama_field] = nilai_baru
    return True


def hapus_pekerjaan(data, id_cari):
    """Menghapus pekerjaan dengan ID tertentu dari list.
    Return True jika berhasil, False jika ID tidak ditemukan."""
    pekerjaan = cari_pekerjaan(data, id_cari)
    if pekerjaan is None:
        return False
    data.remove(pekerjaan)
    return True


def hitung_rekap(data):
    """Menghitung jumlah pekerjaan untuk tiap status (loop + dictionary + if).
    Return dictionary, contoh: {"Tersedia": 2, "Proses": 1, "Selesai": 0}."""
    rekap = {}
    for status in DAFTAR_STATUS:
        rekap[status] = 0
    for pekerjaan in data:
        status = pekerjaan["status"]
        if status in rekap:
            rekap[status] += 1
    return rekap
