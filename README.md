# SwaraBridge (MVP)

Prototype awal *wearable translator* berbasis web untuk membantu komunikasi teman tunarungu / *non-verbal* melalui antarmuka **Push-to-Talk**, pencocokan frasa inti (**RapidFuzz**), dan sintesis suara (**Edge TTS**) di atas **FastAPI**.

## Filosofi Nama
Nama **SwaraBridge** dipilih sebagai gambaran jembatan komunikasi—membantu pesan pengguna tersampaikan secara jelas dan selaras ke lingkungan sekitar pada momen yang dibutuhkan.

## Struktur Proyek
```text
swarabridge/
├── main.py          # Aplikasi tunggal FastAPI (frasa inti, API, TTS & UI web)
├── requirements.txt # Dependensi utama Python
├── .gitignore       # Pengabaian file sementara & audio
└── README.md        # Dokumentasi proyek

// CARA MENJALANKANNYA di LOKAL
  python -m pip install fastapi uvicorn[standard] python-multipart edge-tts rapidfuzz
  python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
Buka http://localhost:8000 di browser (atau http://localhost:8000/docs untuk mencoba endpoint API).

Catatan Status MVP & Rencana Lanjutan
Status saat ini: Berjalan di lingkungan Windows dengan Python 3.15 menggunakan alur pencocokan frasa (rapidfuzz), TTS (edge-tts), dan simulasi/pengujian input teks sambil menghindari kendala kompilasi faster-whisper/Rust pada Python 3.15.
Rencana berikutnya: Mengintegrasikan Web Speech API pada antarmuka web untuk uji coba mikrofon browser secara langsung, serta menyiapkan environment terpisah (Python 3.11/3.12) apabila ingin mengaktifkan ASR lokal penuh.

<img width="397" height="340" alt="Screenshot 2026-12-07 190409" src="https://github.com/user-attachments/assets/a755e871-cf5f-4ef4-bbd0-a981d3d7fedb" />


