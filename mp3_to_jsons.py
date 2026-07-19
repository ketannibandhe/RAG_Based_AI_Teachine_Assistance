import os

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import json
import whisper


print("Loading model...")
model = whisper.load_model("small")
print("Model loaded!")

audios = os.listdir("audios")
print(audios)
print(f"Total audio files: {len(audios)}")

os.makedirs("jsons", exist_ok=True)


for audio in audios:

    # print(audio)

    number = audio.split("_")[0]
    title = os.path.splitext(audio.split("_", 1)[1])[0]

    # print(number, title)

    result = model.transcribe(
        f"audios/{audio}",
        # f"audios/output.mp3",
        language="hi",
        task="translate",
        word_timestamps=False
    )

    chunks = []

    for segment in result["segments"]:

        chunks.append({
            "number": number,
            "title": title,
            "start": segment["start"],
            "end": segment["end"],
            "text": segment["text"]
        })

    chunks_with_metadata = {
        "text": result["text"],
        "chunks": chunks
    }

    json_name = os.path.splitext(audio)[0]

    with open(f"jsons/{json_name}.json", "w", encoding="utf-8") as f:
        json.dump(chunks_with_metadata, f, ensure_ascii=False, indent=4)