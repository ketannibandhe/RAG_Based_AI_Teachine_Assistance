import requests
import os
import json
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from read_chunks import create_embedding
from read_chunks import inference
import numpy as np
import joblib

df = joblib.load("embeddings.joblib")

input_query = input("Ask a Question? ")

question_embedding = create_embedding([input_query])[0]

similarity = cosine_similarity(
    np.vstack(df["embedding"]),
    [question_embedding]
).flatten()

top_results = 5

max_indx = similarity.argsort()[::-1][:top_results]

new_df = df.loc[max_indx]

# print(new_df[["title", "number", "text"]])


prompt = f'''
You are provided with a collection of video chunks from the playlist Code with Harry Learn everything in 8 mins. 
Each chunk contains:
- Video number/index
- Video title
- Start timestamp (in seconds)
- End timestamp (in seconds)
- Transcript text


{new_df[["title","number","start","end","text"]].to_json(orient="records")}
-----------------------------------------------------------------------------------------------------------------
{input_query}

The user will ask a question related to the course content.

Your task is to:
1. Analyze the provided video chunks and identify the chunks that best answer the user's question.
2. Clearly mention:
   - The relevant video number/index.
   - The video title.
   - The approximate start and end timestamps where the topic is explained.
3. Briefly summarize what is covered in those timestamps so the user knows what they will learn.
4. If the answer spans multiple videos or timestamps, list all relevant sections in chronological order.
5. Guide the user to watch the recommended video(s) at the specified timestamp(s) for a complete explanation.

If the user's question is unrelated to the course content or cannot be answered using the provided video chunks, politely respond that you can only answer questions related to the course material and ask them to ask a course-related question.hj
'''

with open("prompt.txt","w") as f:
    f.write(prompt)

response = inference(prompt)["response"]
print(response)

with open("response.txt","w") as f:
    f.write(response)

# for index,item in new_df.iterrows():
#     print(index,item["title"],item["text"],item["start"],item["end"])



















# import requests                  # Used to send HTTP requests to the Ollama API.
#                                  # We use this library to communicate with the locally running Ollama server.

# import os                        # Provides functions to interact with the operating system.
#                                  # Here it is used to list all JSON files present inside the "jsons" folder.

# import json                      # Used for reading and writing JSON files.
#                                  # Our transcript chunks are stored as JSON files.

# import pandas as pd              # Pandas is used for handling structured/tabular data.
#                                  # At the end we will convert all chunks into a DataFrame.

# from sklearn.metrics.pairwise import cosine_similarity
# from read_chunks import create_embedding
# import  numpy as np
# import joblib



# df = joblib.load('embeddings.joblib')



# input_query = input("Ask a Question? ")


# # question_embedding = create_embedding([input_query])[0]
# # # # print(question_embedding)

# # # # print(np.vstack(df['embedding'].values))
# # # # print(np.vstack(df['embedding'].shape))

# # similarity = cosine_similarity(np.vstack(df['embedding']),[question_embedding]).flatten()
# # print(similarity)
# # top_results = 3
# # max_indx = (similarity.argsort()[::-1][0:top_results])
# # print(max_indx)

# # new_df = df.loc[max_indx]
# # print(new_df[["title","number","text"]])



# question_embedding = create_embedding([input_query])[0]
# similarity = cosine_similarity(
#     np.vstack(df["embedding"]),
#     [question_embedding]
# ).flatten()

# top_results = 3

# max_indx = similarity.argsort()[::-1][:top_results]

# new_df = df.loc[max_indx]

# print(new_df[["title", "number", "text"]])
