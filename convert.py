import os
import asyncio
import whisper
import edge_tts

INPUT_FILE = "input/narasi.mp3"
OUTPUT_FILE = "output/narasi_perempuan.mp3"

print("Memuat model Whisper...")
model = whisper.load_model("base")

print("Mengubah audio menjadi teks...")
result = model.transcribe(INPUT_FILE, language="id")
text = result["text"]

print("Teks hasil transkripsi:")
print(text)


async def generate_voice():
    communicate = edge_tts.Communicate(
        text,
        voice="id-ID-GadisNeural"
    )
    await communicate.save(OUTPUT_FILE)


print("Membuat suara AI perempuan...")
asyncio.run(generate_voice())

print(f"Selesai! File tersimpan di: {OUTPUT_FILE}")