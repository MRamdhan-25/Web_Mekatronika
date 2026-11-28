# DOKUMENTASI SISTEM DESAIN & PANDUAN CMS PRODI TEKNIK MEKATRONIKA UNIVERSITAS TIDAR

Dokumen ini disusun sebagai acuan teknis, visual, dan arsitektural bagi Pengelola Website Program Studi Teknik Mekatronika Fakultas Teknik Universitas Tidar (UNTIDAR) dalam melakukan kustomisasi atau implementasi ulang pada CMS resmi institusi.

---

## 1. Identitas Visual & Palet Warna (Color Palette)

Palet warna dirancang berdasarkan Statuta Universitas Tidar yang dipadukan dengan aksen modern bidang robotika dan mekatronika:

| Peran Warna | Nama Token CSS | Kode Hex | Penggunaan Utama |
| :--- | :--- | :--- | :--- |
| **Deep Academic Navy** | `--primary-navy` | `#0a2540` | Header, top banner background, judul utama (H1/H2), thead tabel |
| **Institutional Blue** | `--primary-blue` | `#144272` | Gradien banner, tombol sekunder, border pemisah tebal |
| **Accent Tech Turquoise** | `--accent-teal` | `#00adb5` | Warna aksen mekatronika/otomasi, tombol utama (CTA), link hover, badge aktif |
| **Bright Cyan Glow** | `--accent-cyan-light` | `#00fff5` | Highlight teks banner, dot status aktif pada ilustrasi cyber-physical |
| **UNTIDAR Gold / Yellow** | `--accent-gold` | `#cc9a33` | Warna sayap elang Statuta UNTIDAR, tombol CMS, lencana penghargaan/prestasi |
| **Neutral Clean Slate** | `--bg-page` | `#f8fafc` | Latar belakang halaman umum |
| **White Surface** | `--bg-surface` | `#ffffff` | Background kartu, dropdown menu, kontainer form |
| **Surface Alt** | `--bg-surface-alt` | `#f1f5f9` | Latar belakang section belang (zebra layout) |
| **Text Primary** | `--text-main` | `#0f172a` | Teks paragraf utama berkontras tinggi |
| **Text Muted** | `--text-muted` | `#475569` | Deskripsi kartu, metadata tanggal, keterangan kurikulum |

---

## 2. Tipografi & Skala Font (Typography Scale)

- **Primary Font Family:** `'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif`  
  *Karakter modern, geometris, sangat mudah dibaca pada layar monitor maupun smartphone.*
- **Monospace Font Family:** `'JetBrains Mono', Consolas, monospace`  
  *Digunakan khusus untuk kode mata kuliah (misal: `MKT101`, `UNI101`) agar presisi dan rapi.*

### Skala Hierarki Ukuran Font:
- **Hero Title (Desktop):** `2.75rem` (`44px`) | Weight: 800 | Line-height: 1.2
- **Hero Title (Mobile):** `2.0rem` (`32px`) | Weight: 800
- **Page Header H1:** `2.25rem` (`36px`) | Weight: 800
- **Section Heading H2:** `2.0rem` (`32px`) | Weight: 800
- **Card Title H3:** `1.2rem` (`19.2px`) | Weight: 700
- **Subsection H4:** `1.05rem` (`16.8px`) | Weight: 700
- **Body Text:** `1.0rem` (`16px`) / `0.925rem` (`14.8px`) | Weight: 400 - 500 | Line-height: 1.6 - 1.7
- **Small & Metadata:** `0.8125rem` (`13px`) | Weight: 500 - 600

---

## 3. Ukuran Komponen, Radius & Elevasi (Spacing & Elevation)

- **Border Radius:**
  - Kecil (`--radius-sm`): `6px` (Badge, tombol kecil, sel kode tabel)
  - Sedang (`--radius-md`): `10px` (Input form, tombol utama, kartu metrik)
  - Besar (`--radius-lg`): `16px` (Kartu artikel, kontainer form kontak, ilustrasi hero)
  - Lingkaran Penuh (`--radius-full`): `9999px` (Pill badge pengumuman)
- **Container Max Width:** `1200px` dengan padding samping `1.5rem` (`24px`).
- **Bayangan (Box Shadow):**
  - Normal (`--shadow-sm`): `0 1px 2px 0 rgba(0, 0, 0, 0.05)`
  - Kartu (`--shadow-md`): `0 4px 6px -1px rgba(0, 0, 0, 0.08)`
  - Hover Elevasi: `0 20px 25px -5px rgba(10, 37, 64, 0.12)` (Memberikan sensasi interaktif saat kursor diarahkan ke kartu).

---

## 4. Struktur Layout Setiap Halaman & Posisi Elemen

### 1. Halaman Beranda (`index.html`)
- **Top Announcement Bar:** Berada di paling atas, menampilkan pengumuman berjalan dan tombol pintas CMS.
- **Sticky Navbar:** Tetap menempel saat di-scroll, menampung logo resmi UNTIDAR Mekatronika, menu dropdown, serta tombol aksi cepat.
- **Hero Banner:** Kolom kiri berupa judul inspiratif, ringkasan prodi, dan tombol CTA. Kolom kanan berupa ilustrasi vektor robotika & laboratorium cyber-physical.
- **Stats Strip:** 4 kartu metrik mengambang di antara batas hero dan konten (144 SKS, Konsentrasi, Gedung FT, Standar OBE).
- **Pilar Keilmuan:** 4 grid kartu yang mengenalkan Mesin, Elektronika, Sistem Kendali, dan Informatika/AI.
- **Agenda & Dokumentasi:** 3 kartu cuplikan kegiatan terbaru dengan badge kategori dan tanggal.
- **Prestasi Unggulan:** 3 kartu rekognisi kompetisi robotika, hibah, dan jurnal internasional.
- **Mitra Kerja Sama:** Grid logo instansi dan asosiasi industri.
- **Footer:** 4 kolom (Profil prodi, navigasi cepat, kegiatan, dan kontak/jam layanan).

### 2. Halaman Profil (`profile.html`)
- **Breadcrumb & Page Header:** Navigasi hirarkis.
- **Section Sejarah:** Artikel narasi pendirian program studi di FT UNTIDAR.
- **Section Visi, Misi & Sasaran:** 3 kartu dengan aksen warna turquoise, biru, dan emas.
- **Section Profil Lulusan & Karir:** 4 kartu peran profesional masa depan lulusan S1 Teknik Mekatronika.

### 3. Halaman Kurikulum (`curriculum.html`)
- **Struktur 4 Pilar Pembelajaran:** Pembagian tahap pembelajaran (Fondasi, Inti Kendali, Aplikasi Robotika, Tahap Profesional).
- **Outcome-Based Education (OBE):** Penjelasan CPL dan rangkuman distribusi beban SKS.

### 4. Halaman Sebaran Mata Kuliah (`courses.html`)
- **Tab Filter Semester Interaktif:** Tombol filter Semester 1 s/d 8.
- **Tabel Akademik:** Format tabel standar akademik (Kode MK, Nama Mata Kuliah, Bobot SKS, Kategori Wajib/Pilihan).

### 5. Halaman Kegiatan (`activities.html`)
- **Tab/Sub-section:** 
  1. Kegiatan Dosen (Riset dan pengabdian masyarakat).
  2. Kegiatan Mahasiswa (Bootcamp, perakitan robot, kunjungan industri).
  3. Kegiatan Program Studi (Lokakarya kurikulum, sertifikasi kompetensi).

### 6. Halaman Prestasi (`achievements.html`)
- Galeri kartu apresiasi kompetisi (Kontes Robot Indonesia/KRI, PKM, jurnal Scopus, dan HKI/Hak Cipta).

### 7. Halaman Kerja Sama (`partners.html`)
- Penjelasan program kemitraan (Magang MBKM, Kuliah Tamu Dosen Praktisi, Hibah Lab).
- Grid kartu mitra DUDI dan perguruan tinggi rekanan.

### 8. Halaman Unduhan (`download.html`)
- Mengadopsi struktur pengelompokan informatif ala DPP UIR:
  1. *Layanan & SOP Mahasiswa Aktif* (Perubahan KRS, cuti kuliah, peminjaman alat lab).
  2. *Kurikulum OBE, CPL & Kalender Akademik* (Buku pedoman kurikulum dan kalender resmi tahun ajaran berjalan).
  3. *Tugas Akhir, Skripsi & Magang Industri (MBKM)* (Template LaTeX/Word dan buku panduan PKL).
  4. *Keselamatan Kerja Laboratorium (K3)* (SOP penanganan tegangan tinggi, manipulator, dan pneumatik).

### 9. Halaman Kontak (`contact.html`)
- Layout 2 kolom: Informasi fisik sekretariat prodi, telepon, email, serta formulir kirim pesan terpadu.
- **Section Transparansi Jam Layanan:** Tabel jam operasional loket tata usaha (Senin–Jumat) beserta jam istirahat sholat dan tombol aksi langsung WhatsApp Helpdesk prodi.

### 10. Panel CMS Simulator (`admin.html`)
- Layout sidebar + main view dashboard.
- Pengaturan urutan & toggle switch visibilitas setiap section homepage.
- Editor teks pengumuman dan informasi prodi yang langsung tersimpan di browser secara real-time.

---

## 5. Referensi Arsitektur & Perbandingan Informatif (DPP UIR x UNTIDAR Mekatronika)

Untuk memfasilitasi mahasiswa magang dan pengembang website dalam menyusun portal yang tidak hanya indah secara visual, namun juga solutif bagi mahasiswa, sistem ini mengintegrasikan:

1. **User-Centric Architecture (Diadaptasi dari `dpp.uir.ac.id`):**
   - Pemisahan jelas antara kebutuhan mahasiswa aktif (SOP KRS, Cuti, Peminjaman Lab) dan kebutuhan publik/calon mahasiswa (Profil, Visi Misi, Akreditasi).
   - Pengorganisasian dokumen unduhan ke dalam kategori terarah agar mahasiswa tidak kebingungan mencari formulir resmi.
   - Transparansi jadwal loket tatap muka dan kontak WhatsApp cepat yang aktif merespons di jam kerja.
2. **Brand & Color Palette Integrity (Sesuai `teknikmekatronika.untidar.ac.id`):**
   - Tetap setia pada warna resmi Statuta Universitas Tidar (Deep Navy `#0a2540`, Classic Blue `#144272`, Untidar Gold `#cc9a33`) dipadukan dengan aksen mekatronika modern (Teal `#00adb5` & Cyan Glow `#00fff5`).
   - Mencegah tampilan generik (anti-slop) dengan memberikan kontras tinggi, kartu berhierarki jelas, dan tipografi akademis.

---

## 5. Daftar Aset & Gambar yang Digunakan

| Nama File Aset | Tipe | Lokasi File | Fungsi & Deskripsi |
| :--- | :--- | :--- | :--- |
| `logo-untidar-mekatronika.svg` | Vektor SVG | `assets/images/` | Logo resmi prodi yang memadukan lambang UNTIDAR, roda gigi mekatronika, dan tipografi fakultas teknik. |
| `hero-illustration.svg` | Vektor SVG | `assets/images/` | Ilustrasi modern lengan robot industri 6-axis, sirkuit IoT, dan node kendali otomasi. |
| `style.css` | Stylesheet | `assets/css/` | Seluruh desain sistem, variabel warna, responsive breakpoints, dan layout tabel. |
| `admin.css` | Stylesheet | `assets/css/` | Styling khusus tata letak dashboard CMS dan toggle switch. |
| `main.js` | Javascript | `assets/js/` | Logika interaksi mobile nav, filter semester, accordions, dan bridge sinkronisasi CMS. |
| `site-data.json` | JSON Data | `assets/data/` | Database referensi sebaran 144 SKS mata kuliah dan profil prodi. |
| `pedoman-akademik-sample.txt`| Berkas Dokumen| `assets/docs/` | Berkas unduhan contoh untuk simulasi download buku pedoman. |

---

## 6. Panduan Implementasi Ulang pada CMS Resmi UNTIDAR

Saat Anda melakukan perubahan pada website resmi Program Studi Teknik Mekatronika melalui CMS institusi (WordPress / Drupal):

1. **Tema & Child-Theme:**  
   Masukkan variabel warna dari file `assets/css/style.css` ke dalam Customizer CSS tema utama.
2. **Modular Section (Gutenberg / Elementor / Beaver Builder):**  
   Setiap section pada prototype ini (`#sec-hero`, `#sec-stats`, `#sec-profilRingkas`, dsb.) dirancang independen. Anda cukup membuat template blok modular pada CMS dengan nama yang sama.
3. **Kategori Post Berita / Kegiatan:**  
   Buat 3 kategori pos di CMS: `Kegiatan Dosen`, `Kegiatan Mahasiswa`, dan `Kegiatan Program Studi`.
4. **Tabel Mata Kuliah:**  
   Gunakan struktur tabel HTML dengan class `.academic-table` yang telah disediakan agar tabel secara otomatis rapi dan tidak terpotong pada smartphone.
5. **Akses Pengelola:**  
   Layout modular ini memastikan staf admin prodi tidak perlu mengedit source code PHP/HTML saat menambah berita atau memperbarui data dosen.
