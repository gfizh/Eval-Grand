# `services/core` — Forum, Governance & Record Service

Layanan inti (*system of record*) yang mengelola siklus hidup laporan forum, tata kelola independen, otentikasi peran, dan pencatatan SLA pemerintah.

## Tanggung Jawab

- **Case & Thread Lifecycle:**
  - Menerima hasil validasi dari **`services/ai`** dan merutekannya lewat **Tiered Confidence Gate** (terbit otomatis untuk layanan publik confidence tinggi, atau masuk antrean **Verifikator Independen** untuk kasus sensitif/abu-abu).
  - Mengelola antrean anonim teragregasi **"Butuh Bukti Tambahan"** bagi laporan yang belum lengkap.
- **Moderated Citizen Actions:**
  - Endpoint **Tambah Bukti** (diteruskan ulang ke `services/ai` sebelum masuk thread) dan **Sanggah Penyelesaian**.
- **RBAC & Governance:**
  - Mengatur hak akses **Publik**, **OPD Responder** (tidak dapat menghapus/menahan laporan), dan **Verifikator Independen**.
  - Menyimpan **Immutable Audit Log** untuk setiap perubahan status, keputusan moderasi, dan alasan penahanan laporan.
- **Record Government Reaction & SLA Worker:**
  - Menjalankan **Public SLA Clock** per kategori urgensi.
  - Mengubah status otomatis menjadi `Overdue / Unanswered` dan memicu **Auto-Escalation** bila tenggat terlewati.
  - Mengirim balasan OPD ke **`services/ai`** untuk *Reaction Quality Audit*, mewajibkan **Proof-of-Action** untuk status `Selesai`, serta mendukung status prosedural untuk kasus hukum (*due process exception*).

## Integrasi

- Menyediakan API utama untuk **`apps/web`** dan menerima payload tervalidasi dari **`services/ai`**.
