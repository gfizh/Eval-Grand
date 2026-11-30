# `services/crawler` — Social Ingestion Service

Layanan pengambilan data (*ingestion*) keluhan masyarakat dari media sosial untuk wilayah pilot **Eval Grand**.

## Tanggung Jawab

- **Multi-Source Adapters (`X, IG, FB`):** Mengambil data terstruktur berisi:
  - **`Post`:** Teks/caption, tautan sumber, media (gambar/video), dan timestamp unggahan.
  - **`Comments`:** Balasan/komentar yang sering memuat detail lokasi, patokan jalan, atau waktu kejadian.
  - **`User`:** Metadata dasar akun pengunggah/komentator untuk diteruskan sebagai sinyal kredibilitas internal.
- **Demo & Manual Submission Endpoint:** Menyediakan input tautan/payload manual atau pemutar dataset simulasi terkurasi untuk kebutuhan *live demo* Hackathon.
- **Normalisasi Payload:** Menyeragamkan format data dari berbagai platform sebelum dikirim ke pipeline validasi AI.

## Batasan Penting

- Tidak melakukan analisis kelayakan publikasi atau penyimpanan data profil warga ke forum publik.
- Output hanya berupa *raw normalized payload* yang dikirim ke **`services/ai`**.
