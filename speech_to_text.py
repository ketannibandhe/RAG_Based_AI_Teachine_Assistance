import os
import json

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import whisper

# Load Whisper model
model = whisper.load_model("base")

# Transcribe audio
result = model.transcribe(
    "audios/output.mp3",
    language="hi",
    task="translate",
    word_timestamps=False
)

# Print translated text
# print(result["text"])

# print(result)

chunks= []
for segment in result["segments"]:
    chunks.append({"Start": segment['start'],
    "End": segment['end'],
    "Text": segment['text']})

# Save complete output as JSON
with open("output.json", "w") as f:
    json.dump(chunks, f)