# Info & Catatan Peluang Kerja (CLI)

Aplikasi berbasis antarmuka baris perintah (*Command Line Interface* / CLI) menggunakan Python untuk mencatat, mencari, mengelola, dan merekap data lowongan atau peluang kerja dengan penyimpanan permanen berformat JSON.

---

## Identitas Proyek
* **Mata Pelajaran:** Pemrograman Terstruktur (PAS - Project Based)
* **Nama:** Muhammad Rif'at
* **Kelas:** X RPL
* **Tema SDGs:** SDGs 8 — Pekerjaan Layak dan Pertumbuhan Ekonomi (*Decent Work and Economic Growth*)

---

## Latar Belakang Masalah & Keterkaitan SDGs 8
Banyak pencari kerja pemula atau lulusan baru sering kehilangan informasi lowongan kerja karena catatan tersebar di berbagai tempat, lupa tenggat waktu, atau tidak memantau progres lamaran (*Tersedia*, *Proses*, hingga *Selesai*). Aplikasi ini mendukung **SDGs 8 (Pekerjaan Layak dan Pertumbuhan Ekonomi)** dengan menyediakan sistem pencatatan peluang kerja yang terstruktur sehingga pengguna dapat mengelola informasi lowongan (gaji, jenis kontrak, persyaratan, dan status) secara rapi dan efektif.

---

## Fitur Utama
1. **Tambah Data Peluang Kerja:** Mencatat informasi lowongan baru meliputi nama pekerjaan, nama perusahaan/penyedia kerja, lokasi, jenis pekerjaan (*Penuh Waktu, Paruh Waktu, Kontrak, Magang, Freelance*), gaji/upah, persyaratan, dan status (*Tersedia, Proses, Selesai*).
2. **Lihat & Cari Data:** Menampilkan seluruh daftar peluang kerja yang tersimpan serta mencari data berdasarkan kata kunci tertentu.
3. **Ubah Data / Status:** Memperbarui informasi atau status lowongan yang sudah tercatat.
4. **Hapus Data:** Menghapus data peluang kerja dari daftar berdasarkan nomor data.
5. **Rekap Data:** Menampilkan ringkasan statistik jumlah peluang kerja berdasarkan statusnya (*Tersedia*, *Proses*, *Selesai*).
6. **Penyimpanan Otomatis (`data.json`):** Seluruh perubahan data otomatis disimpan ke file `data.json`.

---

## Struktur File & Alur Data
Aplikasi ini memisahkan tanggung jawab kode menjadi 3 modul Python dan 1 file penyimpanan data:

```text
main.py (Menu & Input User) 
   │
   ▼
logika.py (Validasi Input & Pengolahan CRUD/Rekap) 
   │
   ▼
db_manager.py (Baca & Simpan File JSON) 
   │
   ▼
data.json (Penyimpanan Permanen)
link pengumpulan vidio
https://drive.google.com/file/d/1WoWUZQxxMzo262lQQFRCSJbmaOSYFg1a/view?usp=sharing
