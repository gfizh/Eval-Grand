# `services/ai` — AI Validation & Audit Engine

Otak pemrosesan AI untuk memvalidasi keluhan media sosial sekaligus mengaudit kualitas balasan pemerintah.

## Tanggung Jawab

- **4-Dimension Validation (`Location, Context, Date, Relevance`):**
  - Ekstraksi dan pengayaan fakta dari gabungan `Post + Comments`.
  - Pencocokan entitas lokasi terhadap peta wilayah pilot & daftar kewenangan OPD/APH.
  - Deteksi tanggal aktual untuk menyaring *repost* foto/video kejadian lama atau sarkasme.
- **Internal Credibility & Anti-Buzzer Scoring:**
  - Menganalisis metadata `User` secara **internal saja** untuk mendeteksi pola bot/buzzer tanpa mengekspos identitas akun ke publik.
- **Guardrails & Redaction:**
  - Klasifikasi tingkat sensitivitas (*Layanan Publik* vs *Sensitif/Hukum*).
  - **PII Redaction:** Menyamarkan nama pribadi, nomor telepon, dan identitas terduga pelaku.
- **Anti-*"No Viral No Justice"* Scoring & Clustering:**
  - Mengelompokkan laporan duplikat dari warga berbeda (*clustering*).
  - Menghitung skor prioritas dari **Dampak/Urgensi + Kelengkapan Bukti**, bukan dari *like/share*.
- **AI Reaction Quality Audit:**
  - Mengevaluasi balasan resmi OPD dari **`services/core`** untuk membedakan template normatif (*"sedang kami koordinasikan"*) dengan rencana aksi nyata (jadwal, tindakan, PIC).

## Integrasi

- **Input:** Raw payload dari **`services/crawler`**, bukti tambahan warga, dan draf balasan OPD dari **`services/core`**.
- **Output:** Hasil validasi terstruktur, skor prioritas/confidence, versi teks teredaksi, dan hasil audit respon ke **`services/core`**.
