# How to use this RAG AI Teaching assisstant to your own data

## Step 1 - collect your videos
Move all your video files to a videos folder

## Step 2 - convert video to mp3 - (use step1_video_to_mp3.py)
convert all your videos to mp3 format using ffmpeg

## Step 3 - convert mp3 to json - (use step2_mp3_to_json.py)
convert all the mp3 files json using whisper

## Step 4 - convert json to vector embeddings - (use step3_json_to_joblib.py)
convert all the json files to vector embeddings using ollama bge-m3 model and store it in dataframe in emdeddings.joblib

## Step 5 - Process the input questions, Read joblib and load it in memory, Prompt generation and feed it to LLM
Process the input question and convert it to vector embedding. Read the above created joblib file and save it in memory. Write a detailed prompt and pass the prompt to LLM and get response