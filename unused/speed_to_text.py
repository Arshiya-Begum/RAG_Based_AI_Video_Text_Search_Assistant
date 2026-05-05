import whisper
import json

model = whisper.load_model("large-v2")

result = model.transcribe(audio = "sample.mp3",
                          language="hi",
                          task="translate",
                          word_timestamps=False)
print(result["segments"])
chunks = []
for segement in result["segments"]:
    chunks.append({"start" : segement["start"], "end" : segement["end"], "text" : segement["text"]})
print(chunks)

fp = open("output.json", "w")
json.dump(chunks,fp)
fp.close()