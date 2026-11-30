# `apps/web` — Unified Frontend Portal

Antarmuka web terpadu **Eval Grand** yang menyajikan tampilan berbeda berdasarkan peran pengguna (*role-based views*) dalam satu aplikasi frontend.

## Tanggung Jawab

- **Public Accountability View:**
  - Feed laporan tervalidasi dan teredaksi PII (*Standalone Public Forum*).
  - Antrean teragregasi **"Butuh Bukti Tambahan"** untuk laporan yang belum lengkap.
  - Interaksi warga terbatas (*Moderated Evidence-Only*): **Tambah Bukti** dan **Sanggah Penyelesaian** (tanpa kolom komentar bebas).
  - **Public SLA Scorecard** untuk melihat kinerja dan keterlambatan (*Overdue*) tiap instansi.
- **Internal Pemda / OPD View:**
  - Kotak masuk laporan sesuai routing wilayah pilot dan kewenangan OPD/APH.
  - Dossier bukti pendukung, indikator prioritas urgensi, dan form tindak lanjut resmi (*Proof-of-Action* / status prosedural).
- **Independent Verifier Console:**
  - Antrean moderasi untuk *Tiered Confidence Gate* (kasus Sensitif/Hukum atau AI confidence abu-abu) beserta form alasan log audit.

## Integrasi

- Berkomunikasi dengan **`services/core`** melalui REST/API untuk seluruh data forum, otentikasi/RBAC, unggah bukti tambahan, dan metrik SLA.
