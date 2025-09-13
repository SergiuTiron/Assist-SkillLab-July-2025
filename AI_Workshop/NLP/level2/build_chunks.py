# build_chunks_music.py  (fixed)
import os, json
from collections import defaultdict
import pandas as pd
import psycopg2
from dotenv import load_dotenv
from tqdm import tqdm

load_dotenv()
conn = psycopg2.connect(
    dbname   = os.getenv("POSTGRES_DB"),
    user     = os.getenv("POSTGRES_USER"),
    password = os.getenv("POSTGRES_PASSWORD"),
    host     = os.getenv("POSTGRES_HOST", "localhost"),
    port     = os.getenv("POSTGRES_PORT", "5432")
)

# 1. base songs (limit 100)
songs = pd.read_sql("""
    SELECT track_id, title, artist_name, year,
           duration, tempo, loudness
    FROM songs
    LIMIT 100;
""", conn)

# 2. extra tables
ids_tuple = tuple(songs.track_id.tolist())
artist_terms = pd.read_sql(
    "SELECT track_id, term FROM artist_terms WHERE track_id IN %(ids)s;",
    conn, params={"ids": ids_tuple}
)
mbtags = pd.read_sql(
    "SELECT track_id, tag FROM artist_mbtags WHERE track_id IN %(ids)s;",
    conn, params={"ids": ids_tuple}
)
conn.close()

def collect_values(df, col):
    d = defaultdict(set)
    for _, r in df.iterrows():
        d[r.track_id].add(r[col])
    return {k: ", ".join(sorted(v)) for k, v in d.items()}

term_dict = collect_values(artist_terms, "term")
tag_dict  = collect_values(mbtags, "tag")

def fmt_num(label, val, suffix=""):
    if pd.notnull(val):
        return f"{label}: {round(val,1)}{suffix}"
    return ""

chunks = []
for _, row in tqdm(songs.iterrows(), total=len(songs), desc="Building chunks"):
    parts = [
        f"Title: {row.title}"               if pd.notnull(row.title)        else "",
        f"Artist: {row.artist_name}"        if pd.notnull(row.artist_name)  else "",
        f"Year: {int(row.year)}"            if pd.notnull(row.year)         else "",
        f"Terms: {term_dict.get(row.track_id,'')}" if term_dict.get(row.track_id) else "",
        f"Tags: {tag_dict.get(row.track_id,'')}"  if tag_dict.get(row.track_id)  else "",
        fmt_num("Tempo",    row.tempo,    " BPM"),
        fmt_num("Duration", row.duration, " s"),
        fmt_num("Loudness", row.loudness, " dB"),
    ]
    text = "\n".join([p for p in parts if p])
    chunks.append({"id": row.track_id, "text": text})

os.makedirs("data", exist_ok=True)
with open("data/chunks_music.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

print(f"✅ Generated {len(chunks)} chunks and saved to data/chunks_music.json")
