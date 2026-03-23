import requests
import os
import json
import numpy as np
import pandas as pd 
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()["embeddings"]
    return embedding

jsons = os.listdir("newjsons")
my_dicts = []#stores all chunks data
chunk_id = 0#unique id for every text chunk

for json_file in jsons:
    with open(f"newjsons/{json_file}") as f:
        content = json.load(f)#read json content 
    print(f"Creating Embeddings for {json_file}")
    embeddings = create_embedding([c['text'] for c in content['chunks']])#extract all text from chunks and send them to emdedding model.
    
    for i,chunk in enumerate(content['chunks']):
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[i]
        chunk_id += 1
        my_dicts.append(chunk)

df=pd.DataFrame.from_records(my_dicts)#converting list of dictionaries -->pandas dataframe
#save this dataframe
joblib.dump(df,'embeddings.joblib')