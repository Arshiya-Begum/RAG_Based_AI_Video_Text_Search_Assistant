import whisper
import json
import os

model = whisper.load_model("large-v2")

audios = os.listdir("audios")

for audio in audios:
    audio_number = audio.split("_")[0]
    audio_title = audio.split("_")[1][:-4]
    result = model.transcribe(audio = f"audios/{audio}",
    # result = model.transcribe(audio = "sample.mp3",
                          language="hi",
                          task="translate",
                          word_timestamps=False)
    chunks = []
    for segement in result["segments"]:
        chunks.append({"number" : audio_number, "title" : audio_title, "start" : segement["start"], "end" : segement["end"], "text" : segement["text"]})

    chunks_with_metadata = {"chunks" : chunks, "text": result["text"]}

    with open(f"jsons/{audio_number}_{audio_title}.json", "w") as f:
        json.dump(chunks_with_metadata, f)

