# ML Models Storage

Folder ini digunakan untuk menyimpan model machine learning agar tidak perlu download ulang setiap rebuild container.

## Models yang akan disimpan:

1. **sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2**
   - Digunakan untuk: Text embedding (multilingual)
   - Size: ~100-200 MB
   - Path: `/app/models/sentence-transformers/`

2. **indobert-base-p1**
   - Digunakan untuk: Indonesian language processing
   - Size: ~400-500 MB
   - Path: `/app/models/indobert-base-p1/`

## Cache Strategy

Models akan di-download otomatis saat pertama kali digunakan dan disimpan di folder ini. Pada rebuild berikutnya, models akan di-load dari folder ini tanpa perlu download ulang.

## Environment Variables

- `TRANSFORMERS_CACHE=/app/models`
- `SENTENCE_TRANSFORMERS_HOME=/app/models`

## Struktur Folder

```
backend/storage/
├── models/          # ML models cache (bind mount ke /app/models)
├── uploads/         # PDF uploads (bind mount ke /app/storage/uploads)
└── README.md
```

## Notes

- Jangan delete folder ini jika tidak ingin re-download models
- Models akan otomatis ter-cache setelah first run
- Total size bisa mencapai 1-2 GB
