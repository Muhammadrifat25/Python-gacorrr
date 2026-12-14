# main.py
# Tugas file ini: menampilkan menu, menerima pilihan pengguna,
# memanggil fungsi dari logika.py dan db_manager.py, lalu menampilkan hasilnya.
# Jalankan aplikasi dengan:  python main.py

import db_manager
import logika


# ---------- Fungsi tampilan ----------

def tampilkan_menu():
    """Mencetak menu utama."""
    print("\n==============================")
    print("          KERJAKITA")
    print("  Info & Catatan Peluang Kerja")
    print("==============================")
    print("1. Tambah peluang kerja")
    print("2. Lihat daftar peluang kerja")
    print("3. Ubah data peluang kerja")
    print("4. Hapus data peluang kerja")
    print("5. Tampilkan rekap status")
    print("6. Keluar")


def tampilkan_pekerjaan(pekerjaan):
    """Mencetak satu data pekerjaan dengan rapi."""
    print("-" * 40)
    print(f"ID           : {pekerjaan['id']}")
    print(f"Pekerjaan    : {pekerjaan['nama_pekerjaan']}")
    print(f"Perusahaan   : {pekerjaan['perusahaan']}")
    print(f"Lokasi       : {pekerjaan['lokasi']}")
    print(f"Jenis        : {pekerjaan['jenis']}")
    print(f"Gaji/upah    : {logika.format_gaji(pekerjaan['gaji'])}")
    print(f"Persyaratan  : {pekerjaan['persyaratan']}")
    print(f"Status       : {pekerjaan['status']}")


def cek_data_kosong(data):
    """Jika data kosong, cetak pesan dan return True. Jika ada isi, return False."""
    if len(data) == 0:
        print("Data masih kosong. Tambahkan peluang kerja lebih dulu (menu 1).")
        return True
    return False


def tampilkan_daftar(data):
    """Mencetak semua data pekerjaan, atau pesan jika data kosong."""
    if cek_data_kosong(data):
        return
    print(f"\n=== DAFTAR PELUANG KERJA ({len(data)} data) ===")
    for pekerjaan in data:
        tampilkan_pekerjaan(pekerjaan)
    print("-" * 40)


def tampilkan_rekap(rekap):
    """Mencetak jumlah per status dan total seluruh data."""
    total = 0
    print("\n=== REKAP STATUS PEKERJAAN ===")
    for status in rekap:
        print(f"{status:<10}: {rekap[status]}")
        total += rekap[status]
    print("-" * 20)
    print(f"{'Total':<10}: {total}")


def simpan_perubahan(data, pesan_sukses):
    """Menyimpan data ke JSON lalu menampilkan hasilnya (berhasil atau gagal)."""
    if db_manager.simpan_data(data):
        print(pesan_sukses)
    else:
        print("GAGAL menyimpan ke data.json. Periksa izin folder/file.")


# ---------- Fungsi alur tiap menu ----------

def proses_tambah(data):
    """Alur menu 1: input data baru -> tambah ke list -> simpan."""
    print("\n=== TAMBAH PELUANG KERJA ===")
    pekerjaan = logika.tambah_pekerjaan(data)
    simpan_perubahan(data, f"Data berhasil ditambahkan dengan ID {pekerjaan['id']}.")


def proses_ubah(data):
    """Alur menu 3: input ID -> cek ketemu -> pilih bagian -> input nilai baru -> simpan."""
    print("\n=== UBAH DATA PELUANG KERJA ===")
    if cek_data_kosong(data):
        return
    id_cari = logika.input_angka_positif("Masukkan ID yang ingin diubah: ")
    pekerjaan = logika.cari_pekerjaan(data, id_cari)
    if pekerjaan is None:
        print(f"ID {id_cari} tidak ditemukan.")
        return

    print("Data saat ini:")
    tampilkan_pekerjaan(pekerjaan)
    nama_field = logika.pilih_field()
    nilai_baru = logika.minta_nilai_field(nama_field)
    if logika.ubah_pekerjaan(data, id_cari, nama_field, nilai_baru):
        simpan_perubahan(data, "Data berhasil diubah.")
    else:
        print("Data gagal diubah.")


def proses_hapus(data):
    """Alur menu 4: input ID -> cek ketemu -> konfirmasi -> hapus -> simpan."""
    print("\n=== HAPUS DATA PELUANG KERJA ===")
    if cek_data_kosong(data):
        return
    id_cari = logika.input_angka_positif("Masukkan ID yang ingin dihapus: ")
    pekerjaan = logika.cari_pekerjaan(data, id_cari)
    if pekerjaan is None:
        print(f"ID {id_cari} tidak ditemukan.")
        return

    print("Data yang akan dihapus:")
    tampilkan_pekerjaan(pekerjaan)
    if logika.konfirmasi("Yakin ingin menghapus data ini?"):
        if logika.hapus_pekerjaan(data, id_cari):
            simpan_perubahan(data, "Data berhasil dihapus.")
        else:
            print("Data gagal dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def proses_rekap(data):
    """Alur menu 5: hitung rekap status -> tampilkan."""
    if cek_data_kosong(data):
        return
    rekap = logika.hitung_rekap(data)
    tampilkan_rekap(rekap)


# ---------- Program utama ----------

def main():
    """Memuat data dari JSON, lalu menjalankan menu berulang sampai pengguna keluar."""
    data = db_manager.baca_data()

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == "1":
            proses_tambah(data)
        elif pilihan == "2":
            tampilkan_daftar(data)
        elif pilihan == "3":
            proses_ubah(data)
        elif pilihan == "4":
            proses_hapus(data)
        elif pilihan == "5":
            proses_rekap(data)
        elif pilihan == "6":
            print("Terima kasih telah menggunakan KerjaKita. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 1 sampai 6.")


# Bagian ini hanya jalan jika file dijalankan langsung (python main.py)
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Jika pengguna menekan Ctrl+C, program berhenti dengan rapi
        # (data sudah tersimpan setiap selesai tambah/ubah/hapus)
        print("\nProgram dihentikan. Data yang sudah disimpan aman.")
