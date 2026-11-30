# Eval Grand — Monorepo

Platform akuntabilitas publik berbasis AI yang menjembatani keluhan warga di media sosial (X, Instagram, Facebook) dengan tindak lanjut Pemerintah Daerah dan Aparat Penegak Hukum.

Lihat desain lengkap produk pada [PLAN.md](./PLAN.md) dan latar belakang masalah pada [abstract.md](./abstract.md).

## Struktur Monorepo

```text
eval-grand/
├── apps/
│   └── web/               # Frontend Portal (Public Forum, Internal OPD, Verifier Console)
├── services/
│   ├── crawler/           # Social Ingestion Service (X, IG, FB: Post, Comments, User)
│   ├── ai/                # AI Validation, PII Redaction, Priority Scoring & Reaction Audit
│   └── core/              # Forum Core, Governance, Audit Log, RBAC & SLA Worker
├── abstract.md            # Kajian masalah (No Viral No Justice vs Trial by Social Media)
├── PLAN.md                # Product & System Master Plan
└── README.md              # Dokumentasi utama monorepo
```

## Alur Kerja Antar-Service

```text
[services/crawler] ──► [services/ai] ──► [services/core] ◄──► [apps/web]
  (Crawl Sosmed)      (Validate & Audit)  (Forum & SLA)       (Dual-View UI)
```

1. **`services/crawler`** mengambil unggahan (`Post`, `Comments`, `User`) dan meneruskannya sebagai *raw ingestion payload*.
2. **`services/ai`** memvalidasi `Location, Context, Date, Relevance`, memperkaya fakta dari `Comments`, menilai kredibilitas `User` secara internal, menyamarkan PII, dan menghitung skor prioritas non-viral.
3. **`services/core`** menyimpan laporan, menjalankan *Tiered Confidence Gate*, mengelola **Public & Internal View**, mencatat *Immutable Audit Log*, serta memantau **SLA Clock & Auto-Escalation**.
4. **`apps/web`** menyajikan antarmuka terpadu untuk Publik, Verifikator Independen, dan OPD Responder.
