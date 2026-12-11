import os
import time
import psycopg

from dotenv import load_dotenv
from pgvector.psycopg import register_vector

load_dotenv(override=True)

print("Connecting to Supabase...", flush=True)

start = time.perf_counter()

with psycopg.connect(
    os.getenv("DATABASE_URL"),
    sslmode="require",
    connect_timeout=10,
    options="-c statement_timeout=15000"
) as connection:

    print("Database connected successfully!")

    print("Connection time:",
          time.perf_counter() - start, "seconds")

    print("Registering pgvector...", flush=True)

    register_vector(connection)

    print("pgvector registered successfully!")

    with connection.cursor() as cursor:

        print("Executing SQL query...", flush=True)

        cursor.execute(
            "SELECT COUNT(*) FROM document_chunks"
        )

        result = cursor.fetchone()

        print("Total chunks:", result[0])

print("Database test completed!")