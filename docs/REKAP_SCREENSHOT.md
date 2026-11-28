# REKAPITULASI ASET DAN SCREENSHOT PROTOTYPE
Program Studi S1 Teknik Mekatronika - Universitas Tidar

Seluruh halaman prototype telah berhasil dibangun, diuji, dan diambil tangkapan layarnya (*screenshot*) secara otomatis menggunakan peramban Google Chrome headless pada resolusi desktop standar (1280x960).

---

## 1. Daftar Halaman & Berkas Screenshot

| No | Nama Halaman | Berkas HTML | Berkas Screenshot | Status Desain |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Beranda** | [`index.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/index.html) | [`01-beranda.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/01-beranda.png) | Selesai (Hero, Stats, 4 Pilar, Kegiatan, Prestasi, Mitra) |
| 2 | **Profil** | [`profile.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/profile.html) | [`02-profil.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/02-profil.png) | Selesai (Sejarah Pendirian, Visi, Misi, Tujuan, Profil Karir) |
| 3 | **Kurikulum** | [`curriculum.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/curriculum.html) | [`03-kurikulum.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/03-kurikulum.png) | Selesai (Tahapan Pembelajaran, Prinsip OBE, Distribusi SKS) |
| 4 | **Sebaran Mata Kuliah**| [`courses.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/courses.html) | [`04-mata-kuliah.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/04-mata-kuliah.png) | Selesai (Tab Filter Semester 1-8, 144 SKS Lengkap) |
| 5 | **Kegiatan** | [`activities.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/activities.html) | [`05-kegiatan.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/05-kegiatan.png) | Selesai (Dokumentasi Dosen, Mahasiswa, Program Studi) |
| 6 | **Prestasi** | [`achievements.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/achievements.html) | [`06-prestasi.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/06-prestasi.png) | Selesai (Kontes Robot Indonesia/KRI, Jurnal Scopus, PKM, HKI) |
| 7 | **Kerja Sama** | [`partners.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/partners.html) | [`07-kerja-sama.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/07-kerja-sama.png) | Selesai (Mitra Magang MBKM, Asosiasi Otomasi, Hibah Lab) |
| 8 | **Unduhan** | [`download.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/download.html) | [`08-unduhan.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/08-unduhan.png) | Selesai (Buku Panduan, Template Skripsi, Form PKL, SOP K3) |
| 9 | **Kontak** | [`contact.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/contact.html) | [`09-kontak.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/09-kontak.png) | Selesai (Alamat Gedung FT, Telepon, Email, Form Pesan) |
| 10 | **Panel CMS Simulator** | [`admin.html`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/admin.html) | [`10-admin-cms.png`](file:///C:/Users/Madokenz/Documents/Web_Mekatronika/prototype/screenshots/10-admin-cms.png) | Selesai (Pengaturan Teks & Toggle Urutan/Visibilitas Section) |

---

## 2. Struktur Berkas Proyek Prototype

```text
Web_Mekatronika/
├── prototype/
│   ├── index.html                  # Halaman Beranda
│   ├── profile.html                # Halaman Profil (Sejarah, Visi, Misi, Sasaran)
│   ├── curriculum.html             # Halaman Kurikulum & OBE
│   ├── courses.html                # Halaman Sebaran Mata Kuliah Semester 1-8
│   ├── activities.html             # Halaman Kegiatan Dosen, Mahasiswa, & Prodi
│   ├── achievements.html           # Halaman Prestasi & Rekognisi
│   ├── partners.html               # Halaman Mitra Kerja Sama DUDI
│   ├── download.html               # Halaman Berkas & Unduhan Dokumen
│   ├── contact.html                # Halaman Kontak & Sekretariat
│   ├── admin.html                  # Simulator Dashboard CMS Pengelola Layout
│   │
│   ├── assets/
│   │   ├── css/
│   │   │   ├── style.css           # Desain sistem akademik (Navy, Gold, Turquoise)
│   │   │   └── admin.css           # Styling khusus Dashboard Simulator CMS
│   │   ├── js/
│   │   │   └── main.js             # Nav mobile, filter semester, sync localStorage
│   │   ├── images/
│   │   │   ├── logo-untidar-mekatronika.svg   # Lambang resmi kombinasi prodi
│   │   │   └── hero-illustration.svg          # Ilustrasi lengan robot & otomasi
│   │   ├── data/
│   │   │   └── site-data.json      # Struktur JSON data kurikulum 144 SKS
│   │   └── docs/
│   │       └── pedoman-akademik-sample.txt   # File contoh download berkas
│   │
│   ├── screenshots/                # Tangkapan layar dari 10 halaman prototype
│   └── docs/
│       ├── DOKUMENTASI_DESAIN.md   # Panduan warna, font, ukuran, tata letak & CMS
│       └── REKAP_SCREENSHOT.md     # Berkas ini
```
