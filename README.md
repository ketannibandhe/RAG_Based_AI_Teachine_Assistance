# 🎓 RAG-Based AI Teaching Assistant

An AI-powered Teaching Assistant that answers course-related questions by retrieving the most relevant lecture and timestamp from a collection of educational videos.

Instead of searching manually through hours of video lectures, users can simply ask a question such as:

> "Which lecture explains Constructors?"
> "Where are Python decorators explained?"
> "Which lecture covers CSS Flexbox?"

The system returns:
- 📹 Relevant Lecture
- ⏱ Timestamp
- 📖 Explanation
- 🤖 LLM-generated response

---

# Project Workflow

The complete pipeline is shown below.

```
Video Lectures
      │
      ▼
Extract Audio (FFmpeg)
      │
      ▼
Speech-to-Text (Whisper)
      │
      ▼
Transcript
      │
      ▼
Chunk Generation
(timestamp + duration + lecture + text)
      │
      ▼
Embedding Generation
(OpenAI BGE-M3 using Ollama)
      │
      ▼
Store Embeddings
(Pandas DataFrame + Joblib)
      │
      ▼
User Question
      │
      ▼
Question Embedding
      │
      ▼
Cosine Similarity Search
      │
      ▼
Top Matching Chunks
      │
      ▼
LLM (Llama 3.2 via Ollama)
      │
      ▼
Final Answer
```

---

# Project Structure

```
RAG_project/

│
├── videos/
│       001_python in 8 Minutes.mp4
│       002_C Language in 9 Minutes.mp4
│       ...
│
├── audios/
│       001_python in 8 Minutes.mp3
│       002_C Language in 9 Minutes.mp3
│       ...
│
├── jsons/
│       001_python in 8 Minutes.json
│       ...
│
├── create_chunks.py
├── read_chunks.py
├── process_incoming.py
├── embeddings.joblib
├── prompt.txt
├── response.txt
├── requirements.txt
└── README.md
```

---

# Naming Convention

Videos should follow this format:

```
001_Python in 8 Minutes.mp4

002_C Language in 9 Minutes.mp4

003_Java in 7 Minutes.mp4
```

The first number is treated as the lecture number.

Everything after "_" becomes the lecture title.

---

# Step 1 — Store Videos

Create a folder

```
videos/
```

Copy all course videos inside it.

Example

```
videos/
    001_Python in 8 Minutes.mp4
    002_C Language in 9 Minutes.mp4
    ...
```

---

# Step 2 — Convert Videos to Audio

Install FFmpeg.

Convert every video into mp3.

Example command

```
ffmpeg -i input.mp4 output.mp3
```

Store all audio files inside

```
audios/
```

---

# Why Convert Video into Text?

Large Language Models cannot understand raw video files.

Therefore,

Video

↓

Audio

↓

Transcript

↓

Embeddings

↓

Semantic Search

Only text can be converted into embeddings.

---

# Step 3 — Generate Transcript using Whisper

Whisper converts each audio into English text.

Model used

```
large-v2
```

Output

```
{
    "text": "...",

    "chunks":[
        {
            "number":"001",
            "title":"Python",

            "start":0,

            "end":8.2,

            "text":"Python is ..."
        }
    ]
}
```

Each chunk stores

- lecture number
- lecture title
- start timestamp
- end timestamp
- transcript

---

# Why Chunking?

Instead of embedding an entire lecture,

we divide it into small semantic chunks.

Example

Chunk 1

```
0 sec
↓

15 sec
↓

Introduction
```

Chunk 2

```
15 sec

↓

30 sec

↓

Variables
```

Chunk 3

```
30 sec

↓

45 sec

↓

Loops
```

Searching small chunks is much more accurate than searching an entire lecture.

---

# Step 4 — Generate Embeddings

Embedding model used

```
BGE-M3
```

Running locally using

```
Ollama
```

Each chunk text is converted into a high-dimensional vector.

Example

```
Chunk Text

↓

Embedding

↓

[-0.12,
0.44,
...
768 values]
```

---

# Why Embeddings?

Suppose we have

```
Cat sat on the mat

Cat is sleeping

Truck driver is sleeping
```

Traditional keyword search only checks matching words.

Embeddings capture semantic meaning.

Therefore

```
Cat sat on mat

Cat is sleeping
```

will be very close.

Whereas

```
Cat sat on mat

Truck driver is sleeping
```

will be far apart.

---

# Step 5 — Store Embeddings

All embeddings are stored inside

```
embeddings.joblib
```

The file contains a Pandas DataFrame.

Each row contains

- chunk_id
- lecture number
- title
- timestamp
- transcript
- embedding

---

# Step 6 — User Query

Example

```
Which lecture explains constructors?
```

The query is converted into an embedding using

```
BGE-M3
```

---

# Step 7 — Cosine Similarity

The query embedding is compared with every chunk embedding.

Using

```
cosine_similarity()
```

If

```
Similarity = 1
```

Vectors are almost identical.

If

```
Similarity = 0
```

Vectors are unrelated.

Top matching chunks are selected.

---

# Step 8 — LLM

The retrieved chunks are passed to

```
Llama 3.2
```

running locally through

```
Ollama
```

The LLM generates a natural language answer.

Example

```
Video Number

Video Title

Timestamp

Short explanation
```

---

# Technologies Used

- Python
- Whisper
- FFmpeg
- Ollama
- BGE-M3
- Llama 3.2
- Pandas
- NumPy
- scikit-learn
- Joblib
- Requests

---

# Install Dependencies

```
pip install -r requirements.txt
```

---

# Install Ollama

Download

https://ollama.com

---

# Pull Models

Embedding model

```
ollama pull bge-m3
```

LLM

```
ollama pull llama3.2
```

---

# Run Ollama

```
ollama serve
```

---

# Run the Project

### 1

Convert videos into audio

↓

### 2

Generate transcripts

```
python create_chunks.py
```

↓

### 3

Generate embeddings

```
python read_chunks.py
```

↓

### 4

Ask questions

```
python process_incoming.py
```

---

# Sample Question

```
Which lecture talks about Constructors?
```

Output

```
Lecture 004

Java in 7 Minutes

Timestamp

237 sec

↓

240 sec

Constructors are introduced in this section...
```

---

# Current Retrieval Pipeline

```
Videos

↓

Audio

↓

Whisper

↓

Transcript

↓

Chunks

↓

Embeddings

↓

Cosine Similarity

↓

Top Chunks

↓

Llama 3.2

↓

Answer
```

---

# Possible Improvements

The current system works well for small educational playlists.

Future improvements include:

- Better chunking strategies
- Overlapping chunks
- Metadata filtering
- Hybrid Search (BM25 + Embeddings)
- Re-ranking retrieved chunks
- Better prompt engineering
- Streaming LLM responses
- Support for multiple courses
- Web interface using Flask
- Chat history and memory
- GPU acceleration for Whisper
- Faster embedding generation
- Support for larger LLMs
- Confidence scores for retrieved chunks

---

# Author

**Ketan Ganesh Nibandhe**

GitHub

https://github.com/ketannibandhe

Project

https://github.com/ketannibandhe/RAG_Based_AI_Teachine_Assistance