import requests
import os
import json
import pandas as pd
import joblib

# ollama bge-m3 model for creating embeddings for the chunks
def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model" : "bge-m3",
        "input" : text_list
    })

    embedding = r.json()["embeddings"]
    return embedding

jsons = os.listdir("jsons") # List all the jsons
chunk_list = []
chunk_id = 0

# Iterating through all the json files
for json_file in jsons:
    # Reading the contents of each json file and writing it into content varaiable
    with open(f"jsons/{json_file}", "r") as fp:
        content = json.load(fp)
    print(f"creating embeddings for {json_file}")
    # Passing list of all the texts in chunks field in each json file and passing to create_embedding function
    embeddings = create_embedding([c['text'] for c in content['chunks']]) # List iterator and collecting all the text fields from chunks feild in json file and forming a list.

    # Iterating through the content variable formed above for each json file and using enumerate to have a index
    for i, chunk in enumerate(content['chunks']):
        chunk["chunk_id"] = chunk_id # adding a new field id in the contents of a chuncks
        chunk["embedding"] = embeddings[i] # adding new feild embedding in the contents of a chunk
        chunk_id += 1
        chunk_list.append(chunk) # final list that contains all the contents of all the json file with embeddings

# forming a dataframe 
df = pd.DataFrame.from_records(chunk_list)
# saving the dataframe using joblib
joblib.dump(df, 'embeddings.joblib')
