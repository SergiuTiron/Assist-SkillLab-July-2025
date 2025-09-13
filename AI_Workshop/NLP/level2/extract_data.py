import os
import pandas as pd
import psycopg2
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

DB_NAME = os.getenv("POSTGRES_DB")
DB_USER = os.getenv("POSTGRES_USER")
DB_PASSWORD = os.getenv("POSTGRES_PASSWORD")
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")

# Connect to PostgreSQL
conn = psycopg2.connect(
    dbname=DB_NAME,
    user=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT
)

# Function to fetch data from a table (limited to 100 rows)
def fetch_table(name):
    print(f"Fetching table: {name}")
    try:
        return pd.read_sql(f"SELECT * FROM {name} LIMIT 100", conn)
    except Exception as e:
        print(f"Error fetching {name}: {e}")
        return pd.DataFrame()

# Fetch all relevant tables
songs_df = fetch_table("songs")
artist_terms_df = fetch_table("artist_terms")
mbtags_df = fetch_table("artist_mbtags")

# Merge tables using 'track_id'
merged_df = songs_df.copy()

if not artist_terms_df.empty and "track_id" in artist_terms_df.columns:
    merged_df = merged_df.merge(
        artist_terms_df[["track_id", "term"]],
        on="track_id", how="left"
    )

if not mbtags_df.empty and "track_id" in mbtags_df.columns:
    merged_df = merged_df.merge(
        mbtags_df[["track_id", "tag"]],
        on="track_id", how="left"
    )

# Save to CSV
merged_df.to_csv("songs_data.csv", index=False)
print("✅ Data saved to songs_data.csv")

# Close connection
conn.close()
