# Voice AI Converter

Project sederhana untuk mengubah audio narasi menjadi suara AI perempuan Indonesia menggunakan **Whisper** dan **Edge TTS**.

## Fitur

- Mengubah audio MP3/WAV menjadi teks otomatis.
- Menghasilkan suara AI perempuan Indonesia.
- Ringan dan gratis.
- Cocok untuk narasi video presentasi, demo aplikasi, dan konten media sosial.

## Struktur Folder

```text
voice-ai/
├── input/
│   └── narasi.mp3
├── output/
├── convert.py
├── requirements.txt
└── README.md
```

## Persyaratan

- Python 3.10 atau lebih baru
- Koneksi internet saat instalasi pertama
- Sistem operasi Windows 10/11, Linux, atau macOS

## Instalasi

Clone atau buat folder project:

```bash
mkdir voice-ai
cd voice-ai
```

Install dependency:

```bash
pip install -r requirements.txt
```

## Menambahkan Audio

Masukkan file audio ke folder `input`.

Contoh:

```text
input/narasi.mp3
```

## Menjalankan Program

```bash
python convert.py
```

Program akan:

1. Membaca file audio dari folder `input`.
2. Mengubah suara menjadi teks menggunakan Whisper.
3. Membuat suara AI perempuan Indonesia menggunakan Edge TTS.
4. Menyimpan hasilnya ke folder `output`.

## Hasil Output

```text
output/narasi_perempuan.mp3
```

## Mengganti Model Whisper

Lebih ringan:

```python
model = whisper.load_model("tiny")
```

Kualitas lebih baik:

```python
model = whisper.load_model("base")
```

## Mengganti Jenis Suara

Perempuan Indonesia:

```python
voice="id-ID-GadisNeural"
```

Laki-laki Indonesia:

```python
voice="id-ID-ArdiNeural"
```

Presenter wanita Amerika:

```python
voice="en-US-JennyNeural"
```

Presenter pria Amerika:

```python
voice="en-US-GuyNeural"
```

## Contoh Penggunaan

Project ini cocok untuk:

- Narasi video demo aplikasi KosinAja.
- Presentasi tugas akhir atau skripsi.
- Konten YouTube dan TikTok.
- Pembuatan voice-over otomatis.

## Lisensi

Project ini menggunakan library open source:

- Whisper
- Edge TTS

Silakan digunakan dan dimodifikasi sesuai kebutuhan.
